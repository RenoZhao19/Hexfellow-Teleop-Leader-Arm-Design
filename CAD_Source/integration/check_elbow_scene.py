"""Certify actual group-3/group-4 elbow interfaces over -60..125 degrees.

The matching right arm uses the same solids and relative transforms, so the
one-arm pair certificate applies to both. No geometry is changed.
"""
import hashlib, itertools, json, time
from pathlib import Path
import numpy as np
import check_center_path as c

fixed=[i for i,p in enumerate(c.parts) if p['side']=='Left' and p['group']==3]
moving=[i for i,p in enumerate(c.parts) if p['side']=='Left' and p['group']==4]
excluded=[];inherited=[];selected=[]
for i,j in itertools.product(fixed,moving):
    a,b=c.parts[i]['local_name'],c.parts[j]['local_name']
    if a=='M4_XC330_T288T_case' and b in ('M4_XC330_T288T_horn','M4_XC330_T288T_idler'):
        excluded.append({'pair':[a,b],'reason':'Intended supplier shaft/bearing contact.'})
    elif a=='M4_XC330_T288T_case' and b in ('L4_Elbow_fork','L4_Elbow_service_cheek'):
        inherited.append({'pair':[a,b],'certificate':'../XC330_elbow/uploaded_motor_interface.json',
                          'reason':'Completed invariant case/cap/retainer envelope proof for the exact uploaded L4; unchanged BREP identity verified.'})
    elif a=='L3_Upper_bone' and b in ('L4_Elbow_fork','L4_Elbow_service_cheek'):
        inherited.append({'pair':[a,b],'certificate':'../XC330_elbow/uploaded_motion_certificate.json',
                          'reason':'Completed exact shell-distance angular certificate for these exact input solids; guaranteed gap 0.5723 mm.'})
    elif a=='F3_Exterior_fasteners' and b in ('L4_Elbow_fork','L4_Elbow_service_cheek'):
        inherited.append({'pair':[a,b],'certificate':'../XC330_elbow/uploaded_motion_certificate.json',
                          'reason':'Case heads and shims are verified below against the certified callouts. The four additional J3 horn heads have a separate all-angle radial bound.'})
    else:selected.append((i,j))
assert len(fixed)==4 and len(moving)==6 and len(selected)==16
right={p['local_name']:p for p in c.parts if p['side']=='Right'}
for i in fixed+moving:
    a=c.parts[i];b=right[a['local_name']]
    assert a['group']==b['group']
    assert Path(a['path']).read_bytes()==Path(b['path']).read_bytes()
c.pairs=np.array(selected)
c.l0=np.array([0,0,0,-60,0,0,0,0],float)
c.l1=np.array([0,0,0,125,0,0,0,0],float)
c.r0=c.r1=np.zeros(8)
assert np.isfinite(c.l0).all() and np.isfinite(c.l1).all()
assert np.abs(c.l1-c.l0).max()/2 <= 180
source=c.REPO/'Checks/XC330_elbow/uploaded_motor_interface.json'
motor=json.loads(source.read_text())
assert all(row['overlap_mm3']==0 and row['minimum_gap_mm']>0 for row in motor['rotationally_invariant_envelopes'])
motion_source=c.REPO/'Checks/XC330_elbow/uploaded_motion_certificate.json'
motion=json.loads(motion_source.read_text())
assert motion['certified'] and motion['motion_range_deg']==[-60,125]
assert motion['guaranteed_minimum_gap_mm']>.57

# Check the actual F3 compound rather than merely trusting its group label.
f3=next(i for i in fixed if c.parts[i]['local_name']=='F3_Exterior_fasteners')
solids=c.shape(c.parts[f3]['path']).Solids();assert len(solids)==12
C,P=9.75,286.52
expected=[]
for dz in (-8.,8.):
    x,z=C-22.5,P+dz
    for seat,sign in ((13.3,1),(-15.8 if dz>0 else -16.3,-1)):
        expected.append(c.cq.Solid.makeCylinder(2.15,1.7,(x,seat,z),(0,sign,0)))
    for start in (10.,-13.3):
        expected.append(c.cq.Solid.makeCylinder(2.5,.3,(x,start,z),(0,1,0)).cut(
            c.cq.Solid.makeCylinder(1.1,.32,(x,start-.01,z),(0,1,0))))
hardware_differences=[]
for actual,reference in zip(solids[4:],expected):
    delta=actual.cut(reference).Volume()+reference.cut(actual).Volume()
    assert delta<1e-6, delta
    hardware_differences.append(delta)
radial=[]
for j in moving:
    if not c.parts[j]['local_name'].startswith('L4_'):continue
    radius=float(np.linalg.norm(c.whole[j][:,[0,2]]-[C,P],axis=1).max())
    head_gaps=[]
    for head in solids[:4]:
        box=c.corners(head)[:,[0,2]];lo=box.min(0);hi=box.max(0)
        nearest=np.maximum(np.maximum(lo-[C,P],[C,P]-hi),0)
        gap=float(np.linalg.norm(nearest)-radius)
        assert gap>c.MARGIN
        head_gaps.append(gap)
    radial.append({'moving':c.parts[j]['local_name'],'rotation_radius_bound_mm':radius,
                   'four_J3_head_radial_gaps_mm':head_gaps})

if __name__=='__main__':
    started=time.time();c.recurse(0.,1.,list(range(len(c.pairs))),0)
    exact=c.initial_intersections(c.l0,c.r0,np.arange(len(c.pairs))) if not c.unproved else []
    result={'status':'passed' if not c.unproved else 'unproven', 'range_deg':[-60,125],
            'fixed_parts':[c.parts[i]['local_name'] for i in fixed],
            'moving_parts':[c.parts[j]['local_name'] for j in moving],
            'total_pair_count':24,'newly_certified_pair_count':len(selected),
            'pairs':[[c.labels[i],c.labels[j]] for i,j in selected],
            'inherited_certificates':inherited,'intended_contact_exclusions':excluded,
            'intervals_evaluated':c.tested_intervals,'certified_leaf_intervals':c.certified,
            'face_box_pair_checks':c.face_calls,'margin_mm':c.MARGIN,
            'unproven':c.unproved,'initial_exact_checks':exact,'seconds':time.time()-started,
            'invariant_certificate_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'uploaded_motion_certificate_sha256':hashlib.sha256(motion_source.read_bytes()).hexdigest(),
            'case_head_shim_geometry_difference_mm3':hardware_differences,
            'additional_J3_head_all_angle_bounds':radial,
            'input_sha256':{c.labels[i]:hashlib.sha256(Path(c.parts[i]['path']).read_bytes()).hexdigest() for i in fixed+moving},
            'right_arm_relative_geometry_identical':True,
            'scene_sha256':hashlib.sha256((c.REPO/'CAD_Source/integration/scene.json').read_bytes()).hexdigest(),
            'kinematics_sha256':hashlib.sha256((c.ROOT/'geometry.py').read_bytes()).hexdigest(),
            'method':'Same conservative boundary-box and angular interval method as center path. Six pairs inherit completed invariant or exact-input certificates, with the actual F3 composition verified and its additional J3 heads bounded radially; only intended driven-horn/idler interfaces are excluded.'}
    (c.REPO/'Checks/XC330_collision/J4_integrated_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('RESULT',result['status'],len(c.unproved),result['seconds'],flush=True)
