"""Proper rigid transforms for real motor geometry in canonical arm-root coordinates.

The right print is F*p with F=mirror y=0. A real supplier motor is placed
by F Q V, where Q is its original vendor placement and V mirrors the
supplier's width (native X). V is used only to derive a proper rotation;
no purchased solid is reflected. Mounting interfaces are width-symmetric,
although supplier internal details need not be exactly symmetric.
"""
import numpy as np

F = np.diag([1., -1., 1., 1.])
SAGITTAL_WORLD = F.copy()
MOTOR_ORIGINS = {
 1: (0.,0.,34.),
 2: (9.75,0.,94.445),
 3: (9.75,0.,185.5),
 4: (9.75,6.5,286.52),
 5: (9.75,0.,366.5),
 6: (9.75,-26.5,458.445),
 7: (26.25,0.,458.445),
 8: (27.75,-8.,535.945),
}
# Native vendor +X direction expressed in the canonical arm frame.
VENDOR_WIDTH_AXES = {
 1:(0.,-1.,0.), 2:(0.,0.,1.), 3:(1.,0.,0.), 4:(0.,0.,1.),
 5:(1.,0.,0.), 6:(-1.,0.,0.), 7:(0.,0.,1.), 8:(1.,0.,0.),
}

def mirror_plane(point, normal):
 point=np.asarray(point,float); normal=np.asarray(normal,float)
 normal=normal/np.linalg.norm(normal)
 m=np.eye(4);m[:3,:3]-=2*np.outer(normal,normal)
 m[:3,3]=point-m[:3,:3]@point
 return m

def motor_transform(joint):
 """Canonical LEFT physical motor geometry -> canonical RIGHT real motor."""
 m=F@mirror_plane(MOTOR_ORIGINS[joint],VENDOR_WIDTH_AXES[joint])
 assert np.isclose(np.linalg.det(m[:3,:3]),1.)
 assert np.allclose(m[:3,:3].T@m[:3,:3],np.eye(3))
 return m

# Canonical positions and axes remain the same for J1..J7. Right joint angles
# change sign at J1/J3/J5/J7 to produce the exact reflected world kinematics.
RIGHT_ANGLE_SIGNS=np.array([-1.,1.,-1.,1.,-1.,1.,-1.])

if __name__=='__main__':
 for j in range(1,9):
  print('J'+str(j), motor_transform(j).tolist())
