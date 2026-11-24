"""Conservative CAD boundary-box / angular interval certificate, no robot commands.

Starting solid nonintersection is checked by fresh exact solid intersections.
Positive continuous boundary separation then rules out crossing and later
containment. Enclosing boxes are OpenCascade boxes,
not sampled/tessellated surface points. Units: millimeters and degrees.
"""
from pathlib import Path
from functools import lru_cache
import csv, hashlib, itertools, json, time
import cadquery as cq
import numpy as np
from geometry import fk, xyz as point, about, PIVOTS as POINTS, SHAFTS as AXES

def chain(q, side):
    return np.array(fk(side.capitalize(), q))

def tf(p, w, a):
    return about(w, p, np.degrees(a))
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.gp import gp_Trsf

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[1]
data=json.loads((REPO/'CAD_Source/integration/scene.json').read_text())
parts=data['parts']
prior=json.loads((REPO/'Checks/XC330_collision/geometry_hashes.json').read_text())
expected={p['side'].lower()+'.'+p['name']:p['sha256'] for p in prior}
for p in parts:
    key=p['side'].lower()+'.'+p['local_name']
    assert hashlib.sha256(Path(p['path']).read_bytes()).hexdigest()==expected[key], key
initial=json.loads((REPO/'Checks/XC330_collision/validation_status.json').read_text())['exact_nominal']
assert initial['positive_intersections']==0
assert 'working_left_trigger0_right_trigger30' in initial['poses']
triggers=json.loads((REPO/'CAD_Source/grip/trigger.json').read_text())
dirs=np.array([[a,b,c] for a in (-1,0,1) for b in (-1,0,1) for c in (-1,0,1) if (a,b,c)>(0,0,0)],float)
dirs/=np.linalg.norm(dirs,axis=1)[:,None]
MARGIN=.01
MAX_DEPTH=10

def corners(s):
    b=Bnd_Box()
    # AddOptimal bounds the trimmed geometry, with shape tolerance included.
    # The non-optimal control-point bounds can be hundreds of millimeters loose.
    BRepBndLib.AddOptimal_s(s.wrapped,b,False,True)
    b.Enlarge(.00001)
    a=b.Get()
    return np.array(list(itertools.product(*zip(a[:3],a[3:]))))

@lru_cache(None)
def shape(path):return cq.Shape.importBrep(path)

whole=np.array([corners(shape(p['path'])) for p in parts])
sides=np.array([p['side'].lower() for p in parts]);groups=np.array([p['group'] for p in parts])
labels=[s+'.'+p['local_name'] for p,s in zip(parts,sides)]
pairs=[]
for i,j in itertools.combinations(range(len(parts)),2):
    if sides[i]==sides[j]:
        if abs(groups[i]-groups[j])<2:continue
    elif sides[i]=='frame' or sides[j]=='frame':
        if (groups[j] if sides[i]=='frame' else groups[i])<2:continue
    pairs.append((i,j))
pairs=np.array(pairs);assert len(pairs)==4089

@lru_cache(None)
def faceboxes(index):
    return np.array([corners(f) for f in shape(parts[index]['path']).Faces()])

def transforms(l,r):
    poses={}
    for side,q in (('left',l),('right',r)):
        mats=chain(q[:7],side)
        t=triggers[side.capitalize()]
        mats=np.concatenate([mats,[mats[-1]@tf(np.array(t['pivot']),np.array(t['axis']),np.radians(q[7]))]])
        poses[side]=mats
    return np.array([np.eye(4) if s=='frame' else poses[s][g] for s,g in zip(sides,groups)])

def extent(index,T):
    v=faceboxes(index)@T[:3,:3].T+T[:3,3]
    dots=v@dirs.T
    return dots.min(1),dots.max(1)

def boundary_lower(a,b):
    alo,ahi=a;blo,bhi=b
    # Chunking caps memory for finely partitioned faces.
    best=np.inf
    for start in range(0,len(alo),64):
        lo=alo[start:start+64];hi=ahi[start:start+64]
        sep=np.maximum(lo[:,None,:]-bhi[None,:,:],blo[None,:,:]-hi[:,None,:]).max(2)
        best=min(best,float(sep.min()))
    return best

tested_intervals=0;face_calls=0;minimum_bound=np.inf;unproved=[];certified=[]
def safe(l,r,hl,hr,ids):
    global face_calls,minimum_bound
    T=transforms(l,r)
    verts=np.einsum('nij,nkj->nki',T[:,:3,:3],whole)+T[:,None,:3,3]
    shifts=np.zeros((len(parts),8))
    for side,q,h in [('left',l,hl),('right',r,hr)]:
        subset=np.flatnonzero(sides==side);mats=chain(q[:7],side);tr=triggers[side.capitalize()]
        points=np.array([point(m,p) for m,p in zip(mats,[*POINTS,tr['pivot']])])
        axes=np.array([m[:3,:3]@a for m,a in zip(mats,[*AXES,tr['axis']])])
        radii=np.max(np.linalg.norm(np.cross(axes[None,None,:,:],verts[subset,:,None,:]-points[None,None,:,:]),axis=-1),axis=1)
        shifts[subset]=radii*2*np.sin(np.radians(h)/2)
    shifts*=np.arange(1,9)[None,:]<=groups[:,None]
    i,j=pairs[ids].T
    shared=np.where(sides[i]==sides[j],np.minimum(groups[i],groups[j]),0)
    growth=((shifts[i]+shifts[j])*(np.arange(1,9)[None,:]>shared[:,None])).sum(1)
    dots=verts@dirs.T;lo=dots.min(1);hi=dots.max(1)
    sep=np.maximum(lo[i]-hi[j],lo[j]-hi[i]).max(1)
    pending=[];cache={}
    for k in np.flatnonzero(sep<=growth+MARGIN):
        a,b=int(i[k]),int(j[k])
        for n in (a,b):
            if n not in cache:cache[n]=extent(n,T[n])
        gap=boundary_lower(cache[a],cache[b]);face_calls+=1
        if gap>growth[k]+MARGIN:
            minimum_bound=min(minimum_bound,gap-growth[k])
        else:pending.append(int(ids[k]))
    return pending

rows=list(csv.DictReader((REPO/'Checks/XC330_collision/regression_395_new.csv').open()))
ends=[next(p for p in rows if p['pose']=='approach_midline_'+str(k)) for k in (0,16)]
l0,r0,l1,r1=[np.fromstring(p[key],sep=' ') for p in ends for key in ('left q deg','right q deg')]
assert all(q.shape==(8,) and np.isfinite(q).all() for q in (l0,r0,l1,r1))
assert max(np.abs(l1-l0).max(),np.abs(r1-r0).max())/2 <= 180
assert np.allclose(np.linalg.norm(AXES,axis=1),1)
assert all(np.isclose(np.linalg.norm(t['axis']),1) for t in triggers.values())

def initial_intersections(left, right, pair_ids):
    """Fresh exact solid checks for all initially overlapping whole-body boxes."""
    T=transforms(left,right)
    v=np.einsum('nij,nkj->nki',T[:,:3,:3],whole)+T[:,None,:3,3]
    lo=v.min(1);hi=v.max(1);i,j=pairs[pair_ids].T
    chosen=np.flatnonzero(np.all(hi[i]>=lo[j],1)&np.all(hi[j]>=lo[i],1))
    moved={};evidence=[]
    for k in chosen:
        a,b=int(i[k]),int(j[k])
        for n in (a,b):
            if n not in moved:
                tr=gp_Trsf();tr.SetValues(*T[n,:3,:].ravel())
                moved[n]=shape(parts[n]['path']).moved(cq.Location(tr))
        common=moved[a].intersect(moved[b])
        volume=sum(s.Volume() for s in common.Solids())
        evidence.append({'pair':[labels[a],labels[b]],'intersection_mm3':volume})
        print('initial solid intersection',labels[a],labels[b],volume,flush=True)
        assert volume < 1e-6, evidence[-1]
    return evidence

def recurse(t0,t1,ids,depth):
    global tested_intervals
    tested_intervals+=1;t=(t0+t1)/2;h=(t1-t0)/2
    l=l0+(l1-l0)*t;r=r0+(r1-r0)*t
    rem=safe(l,r,np.abs(l1-l0)*h,np.abs(r1-r0)*h,np.array(ids,dtype=int))
    print('interval',depth,t0,t1,len(ids),'remaining',len(rem),flush=True)
    if not rem:certified.append([t0,t1]);return
    if depth>=MAX_DEPTH:
        unproved.extend([{'interval':[t0,t1],'pair':[labels[i] for i in pairs[k]]} for k in rem]);return
    recurse(t0,t,rem,depth+1);recurse(t,t1,rem,depth+1)

if __name__=='__main__':
    started=time.time();recurse(0.,1.,list(range(len(pairs))),0)
    exact_initial=initial_intersections(l0,r0,np.arange(len(pairs))) if not unproved else []
    result={'status':'passed' if not unproved else 'unproven','pair_count':len(pairs),'margin_mm':MARGIN,
            'path':'Linear interpolation of the recorded approach_midline endpoints, including trigger angles',
            'left_start_deg':l0.tolist(),'right_start_deg':r0.tolist(),'left_end_deg':l1.tolist(),'right_end_deg':r1.tolist(),
            'intervals_evaluated':tested_intervals,'certified_leaf_intervals':certified,'face_box_pair_checks':face_calls,
            'minimum_face_box_bound_minus_motion_mm':None if np.isinf(minimum_bound) else minimum_bound,
            'unproven':unproved,'seconds':time.time()-started,
            'face_box_gap_scope':'The reported face-box minimum excludes pairs already separated by whole-body boxes; the overall accepted margin is 0.01 mm.',
            'initial_condition':'Fresh exact initial intersections are zero, to 1e-6 mm3, for all overlapping whole-body boxes. All 101 current BREP hashes also match the prior stored geometry manifest.',
            'initial_exact_checks':exact_initial,
            'pair_scope':'Cross-arm pairs; same-arm groups separated by at least two joints; stationary frame against arm groups 2 and higher. Rigid/direct-adjacent and J1/frame contacts are excluded and covered by separate checks.',
            'kinematics_sha256':hashlib.sha256((ROOT/'geometry.py').read_bytes()).hexdigest(),
            'scene_sha256':hashlib.sha256((REPO/'CAD_Source/integration/scene.json').read_bytes()).hexdigest(),
            'trigger_sha256':hashlib.sha256((REPO/'CAD_Source/grip/trigger.json').read_bytes()).hexdigest(),
            'joint_points_mm':POINTS.tolist(),'joint_axes':AXES.tolist(),'trigger_geometry':triggers,
            'method':'Conservative whole-body boxes, then boundary-face boxes; 13 projection directions; sum of rotational chord-displacement bounds with shared upstream transforms canceled. Fresh exact initial solid checks and continuously positive boundary separation exclude crossing/containment.',
            'input_sha256':{labels[i]:hashlib.sha256(Path(p['path']).read_bytes()).hexdigest() for i,p in enumerate(parts)}}
    (REPO/'Checks/XC330_collision/center_path_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('RESULT',result['status'],len(unproved),result['seconds'],flush=True)
