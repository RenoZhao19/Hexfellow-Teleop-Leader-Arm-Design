"""Shared STEP assembly export helpers."""
from functools import lru_cache
import cadquery as cq
import numpy as np
from OCP.gp import gp_Trsf


@lru_cache(None)
def shape(path):
    value=cq.Shape.importBrep(path)
    assert value.Solids(), path
    return value

def as_loc(matrix):
    m=np.asarray(matrix)
    assert np.allclose(m[:3,:3].T@m[:3,:3],np.eye(3))
    assert np.isclose(np.linalg.det(m[:3,:3]),1)
    trsf=gp_Trsf()
    trsf.SetValues(*m[:3,:].ravel())
    return cq.Location(trsf)

def colour(p):
    name=p['local_name'].lower()
    if p['kind']=='print':
        if 'trigger' in name:return '#E97725'
        if p.get('external_shoulder') and p['group']==1 and any(s in name for s in ('faceplate','face_plate','rotating_plate','drive_plate','rotor_plate')):return '#B86E3C'
        if p.get('external_shoulder') and p['group']==0:return '#41474C'
        return '#383E42' if p['side']=='Frame' else '#3B4449'
    if 'insert' in name:return '#B99355'
    if p['kind']=='stock':return '#9CA2A6'
    if any(s in name for s in ('horn','idler')) and 'screw' not in name:return '#7B8287'
    if any(s in name for s in ('case','xm430','xc330')) and not any(s in name for s in ('screw','bolt','fastener','mount_')):return '#3D454A'
    return '#70777C'

def subgroup(p):
    if p['side']=='Frame':return 'Frame_and_mast'
    if p.get('external_shoulder') or p['local_name'].startswith(('M2_XM430','F1_Exterior','L2_Upper')):return p['side']+'_shoulder'
    if p['group']>=7:return p['side']+'_grip'
    return p['side']+'_arm'

def build(rows, target, name):
    top=cq.Assembly(name=name)
    groups={}
    for row in rows:
        group=subgroup(row)
        if group not in groups:groups[group]=cq.Assembly(name=group)
        groups[group].add(shape(row['path']), name=row['name'],loc=as_loc(row['matrix']),color=cq.Color(colour(row)))
    for child in groups.values():top.add(child)
    top.export(str(target))
