"""F05 torso -> tripod adapter: mounts the leader's F01_Arched_torso on a camera tripod.

Replaces the 40 x 40 mm aluminium mast (F03) and the table foot (F02). The tripod is a
generic one found in the lab, used with its pan head removed: what remains is a round
hub with three lobes (21 mm wide, 120 degrees apart), a centre post and a side knob.

Top: 40.30 mm square plug for the torso's 40.60 mm mast socket, locked by the torso's
upper M6 crossbolt (37.0 mm above the torso's bottom face). Bottom: a block that sits
on the three lobe tops, with three slots straddling the lobes, a stepped centre hole
for the hub/post (R15.8 above the lobe tops, R21.8 below, R3 fillet between), and a
hole for the tripod's own knob or an M5 screw on the side between two lobes.

spider_adapter() is the current design. adapter() is the first attempt (a base on the
quick-release plate with a printed 1/4"-20 thread); it is kept for reference only.

All dimensions in mm. Needs numpy, trimesh and manifold3d.
Run: python torso_tripod_adapter.py [output_dir]  ->  F05_Torso_tripod_adapter.stl
"""
import sys
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold, set_circular_segments

set_circular_segments(96)

# Torso socket, measured from F01_Arched_torso.stl.
SOCKET = 40.60
SOCKET_DEPTH = 49.0
CROSSBOLT_Z = (13.98, 37.01)       # above the torso's bottom face
# Plug.
CLEARANCE = 0.15                   # per side
PLUG = SOCKET - 2*CLEARANCE
PLUG_R = 2.5                       # socket corners are ~2.0 R; larger R clears them
PLUG_H = SOCKET_DEPTH - 2.0
TOP_CHAMFER = 1.5
CROSSBOLT_D = 6.8                  # M6 clearance (socket holes are 6.6)
# Base (sits on the quick-release plate; the torso's bottom face sits on its top).
BASE = 56.0                        # matches the torso collar
BASE_R = 4.0
BASE_H = 12.0
# Printed 1/4"-20 UNC internal thread (basic major 6.35, minor 5.35, pitch 1.27),
# opened up for FDM. Too tight: drive the steel screw in once to clean it up.
PITCH = 25.4/20
THREAD_MAJOR = 6.35 + 0.35
THREAD_MINOR = 5.35 + 0.30
THREAD_H = 10.0                    # threaded length from the bottom face
ENTRY_CHAMFER = 0.6                # eases the start and absorbs first-layer squish
SCREW_CLEAR_D = 6.8                # plain hole above the thread for long screws
SCREW_CLEAR_H = 20.0


def rounded_square(size, radius):
    return CrossSection.square([size-2*radius, size-2*radius], center=True).offset(
        radius, JoinType.Round)


def cylinder_along(axis, length, diameter, center):
    body = Manifold.cylinder(length, diameter/2, center=True)
    if axis == 'x':
        body = body.rotate([0, 90, 0])
    elif axis == 'y':
        body = body.rotate([90, 0, 0])
    return body.translate(center)


def thread_cutter(length):
    """Right-hand single-start thread: the section at height z is the base section
    rotated by 360*z/pitch, so a twisted extrusion is an exact helix."""
    n = 240
    theta = np.linspace(0, 2*np.pi, n, endpoint=False)
    u = (-theta/(2*np.pi)) % 1.0                       # axial position along one pitch
    tri = 1-np.abs(2*u-1)                              # 0 at root, 1 at crest
    flank = np.clip((tri-.125)/.75, 0, 1)              # 60-degree flanks with small flats
    r = THREAD_MINOR/2 + (THREAD_MAJOR-THREAD_MINOR)/2*flank
    section = CrossSection([np.c_[r*np.cos(theta), r*np.sin(theta)].tolist()])
    turns = length/PITCH
    return section.extrude(length, n_divisions=int(turns*48), twist_degrees=360*turns)


def adapter():
    base = rounded_square(BASE, BASE_R).extrude(BASE_H)
    straight = PLUG_H - TOP_CHAMFER
    plug = rounded_square(PLUG, PLUG_R).extrude(straight).translate([0, 0, BASE_H])
    tip_scale = (PLUG - 2*TOP_CHAMFER)/PLUG
    tip = rounded_square(PLUG, PLUG_R).extrude(TOP_CHAMFER, scale_top=[tip_scale, tip_scale]).translate(
        [0, 0, BASE_H+straight])
    body = base + plug + tip
    for z in CROSSBOLT_Z:
        for axis in ('x', 'y'):
            body -= cylinder_along(axis, PLUG+10, CROSSBOLT_D, [0, 0, BASE_H+z])
    # Camera screw: printed thread from the bottom face, entry chamfer, clearance above.
    body -= thread_cutter(THREAD_H+0.2).translate([0, 0, -0.1])
    chamfer = Manifold.cylinder(ENTRY_CHAMFER+0.1, THREAD_MAJOR/2+ENTRY_CHAMFER+0.1, THREAD_MAJOR/2-0.1)
    body -= chamfer.translate([0, 0, -0.1])
    body -= Manifold.cylinder(SCREW_CLEAR_H-THREAD_H, SCREW_CLEAR_D/2).translate([0, 0, THREAD_H])
    return body


# --- Version 2: clamp straight onto the tripod's leg casting (head removed) ----------
# Measured on the tripod (z = 0 at the top face of the three lobes):
HUB_R = 15.0                       # round hub the three lobes grow from (knob threads into it)
HUB_CLEAR = 0.8                    # radial clearance of the bore around the ring and the post
BELOW_R_DELTA = 6.0                # below the lobe tops the casting is 6 mm larger in radius (gauge test)
LOBE_W = 21.0                      # each lobe, evenly spaced at 120 degrees
LOBE_CLEAR = 0.4                   # per side
STUD_H = 31.0                      # centre post top above the lobe top face
KNOB_Z = -10.0                     # knob axis below the lobe top face
KNOB_SHAFT_D = 5.0
# Design: a solid block whose underside has three recessed slots for the lobes, a
# bore for the hub and post that continues up inside the hollow plug, and a thin
# flange for the torso to sit on.
LOBE_ANGLES = (0., 120., 240.)     # a lobe on +x: with the torso facing +x a leg points forward
KNOB_ANGLE = 180.                  # knob sits midway between two lobes, behind the torso
SLOT_DEPTH = 18.0                  # how far the lobes go up into the block (encloses the screw counterbore)
FLANGE_T = 8.0                     # block above the lobe top face; torso sits on its top
# The knob corner is solid like the other two; a stepped hole takes a screw that
# replaces the knob (same thread): clearance hole through a thin wall next to the
# hub, counterbore from the outside for the screw head.
KNOB_WALL = 5.0                    # wall left between the counterbore and the hub (was 3)
KNOB_SIDE_EXTRA = 3.0              # the whole screw-side wall (flange + tab) is this much thicker outward:
                                   # the first print cracked on the outer face where the tab meets the flange
COUNTERBORE_D = 11.0               # fits an M5 socket head (8.5) with a hex key
SCREW_PAD_HALF_W = 12.0            # the screw corner keeps only this much either side of the screw
BORE_TOP = STUD_H + 4.0
# Only the upper torso crossbolt is used: the lower one would cross the post.
SPIDER_CROSSBOLT_Z = (CROSSBOLT_Z[1],)


EPS = 0.01                         # overlap between stacked pieces so they fuse into one solid
EDGE_R = 2.0                       # rounds the outside vertical edges of the lower part
EDGE_CHAMFER = 0.8                 # stepped chamfer on the bottom and flange-top outer edges
REVEAL = 0.3                       # small step between the lower part and the flange (a clean parting line)
BORE_CHAMFER = 1.0                 # lead-in at the hub hole
BORE_FILLET = 3.0                  # rounds the inside corner where the hole steps in (root of the screw tab);
                                   # sits above the casting, so the step rises by this much
CB_CHAMFER = 0.8                   # lead-in at the screw counterbore / screw hole


def spider_adapter():
    bore_r = HUB_R + HUB_CLEAR                       # above the lobe tops: ring and post
    low_r = bore_r + BELOW_R_DELTA + 0.03            # below the lobe tops: the casting (+0.03 avoids exact
                                                     # tangencies with the slot edges, which sit at 2 x 10.9)
    # Where the lobe slots leave material at the screw corner (tip of the V between two slots).
    knob_inner = max(low_r, (LOBE_W/2 + LOBE_CLEAR)/np.sin(np.radians(60)))
    # Outline: the 56 mm square, grown outward on the screw side (flange and tab together).
    face = BASE/2 + KNOB_SIDE_EXTRA                  # screw-side outer face (knob frame: knob along +x)
    outline = CrossSection.square([BASE+KNOB_SIDE_EXTRA-2*BASE_R, BASE-2*BASE_R], center=True).translate(
        [KNOB_SIDE_EXTRA/2, 0]).offset(BASE_R, JoinType.Round).rotate(KNOB_ANGLE)
    # Lower part (lobe zone): outline minus the bore, the three lobe slots and the
    # trimmed sides of the screw corner, with the outside edges rounded.
    slot_w = LOBE_W + 2*LOBE_CLEAR
    cb_start = knob_inner + KNOB_WALL
    pad_trim_x = knob_inner - 3.0                    # where the screw tab's sides are trimmed from
    # The screw tab runs 1 mm past the outer face so its front ends flush with the flange:
    # no parting step at the top of the tab (where it cracked) and no coincident faces.
    tab_box = lambda x0, x1: CrossSection.square([x1-x0, 2*SCREW_PAD_HALF_W+2]).translate(
        [x0, -SCREW_PAD_HALF_W-1]).rotate(KNOB_ANGLE)
    lower = outline + tab_box(face-6, face+1)
    for a in LOBE_ANGLES:
        lower -= CrossSection.square([BASE, slot_w]).translate([0, -slot_w/2]).rotate(a)
    trim = CrossSection.square([BASE, BASE]).translate([pad_trim_x, SCREW_PAD_HALF_W])
    trim += CrossSection.square([BASE, BASE]).translate([pad_trim_x, -SCREW_PAD_HALF_W-BASE])
    lower -= trim.rotate(KNOB_ANGLE)
    lower = lower.offset(-EDGE_R, JoinType.Round).offset(EDGE_R, JoinType.Round)    # round convex edges
    lower = lower.offset(1.0, JoinType.Round).offset(-1.0, JoinType.Round)          # soften inside corners
    lower ^= outline.offset(-REVEAL, JoinType.Round) + tab_box(face-8, face+1)   # just inside the flange,
                                                                                  # except the flush screw tab
    for sgn in (1, -1):    # round the tab's two front vertical edges (centre 0.03 out: no tangency at the face)
        y0 = SCREW_PAD_HALF_W - EDGE_R if sgn > 0 else -SCREW_PAD_HALF_W - 1.0
        corner = CrossSection.square([EDGE_R+1, EDGE_R+1]).translate([face-EDGE_R, y0]) - CrossSection.circle(
            EDGE_R).translate([face-EDGE_R+0.03, sgn*(SCREW_PAD_HALF_W-EDGE_R)])
        lower -= corner.rotate(KNOB_ANGLE)
    lower_flush = lower ^ outline                     # for the bottom chamfer (follows the real faces)
    # One solid block, then subtract (everything cut reaches 1 mm past the outline so no
    # cut face coincides with an outside face): the lobe zone, and stepped chamfers on
    # the bottom and flange-top outer edges.
    big = outline.offset(1.0, JoinType.Round)
    body = outline.extrude(SLOT_DEPTH+FLANGE_T).translate([0, 0, -SLOT_DEPTH])
    body -= (big - lower).extrude(SLOT_DEPTH+0.1).translate([0, 0, -SLOT_DEPTH-0.1])
    steps, dz = 4, EDGE_CHAMFER/4
    for k in range(steps):
        frac = (k + 0.5)/steps
        z_bottom = -SLOT_DEPTH + k*dz
        body -= (big - lower_flush.offset(-EDGE_CHAMFER*(1-frac), JoinType.Round)).extrude(dz+0.1+EPS).translate(
            [0, 0, z_bottom-0.1])
        z_top = FLANGE_T - EDGE_CHAMFER + k*dz
        body -= (big - outline.offset(-EDGE_CHAMFER*frac, JoinType.Round)).extrude(
            dz+EPS if k < steps-1 else dz+0.5).translate([0, 0, z_top])
    # Plug into the torso socket.
    straight = PLUG_H - TOP_CHAMFER
    plug = rounded_square(PLUG, PLUG_R).extrude(straight+EPS).translate([0, 0, FLANGE_T-EPS])
    tip_scale = (PLUG - 2*TOP_CHAMFER)/PLUG
    tip = rounded_square(PLUG, PLUG_R).extrude(TOP_CHAMFER, scale_top=[tip_scale, tip_scale]).translate(
        [0, 0, FLANGE_T+straight])
    body += plug + tip
    for z in SPIDER_CROSSBOLT_Z:
        for axis in ('x', 'y'):
            body -= cylinder_along(axis, PLUG+10, CROSSBOLT_D, [0, 0, FLANGE_T+z])
    # Stepped bore as one revolved profile (radius, z): lead-in at the bottom, casting bore
    # up to 0.2 above the lobe tops, a fillet into the step, then the ring/post bore up
    # inside the plug past the post top.
    z0, z_step = -SLOT_DEPTH-0.1, 0.2
    arc = [(low_r - BORE_FILLET + BORE_FILLET*np.cos(t), z_step + BORE_FILLET*np.sin(t))
           for t in np.linspace(0., np.pi/2, 25)]
    profile = [(0., z0), (low_r+BORE_CHAMFER+0.1, z0), (low_r, z0+BORE_CHAMFER+0.1), *arc,
               (bore_r, z_step+BORE_FILLET), (bore_r, BORE_TOP), (0., BORE_TOP)]
    body -= Manifold.revolve(CrossSection([np.array(profile)]), 96)
    # Knob screw: clearance hole; counterbore only if the wall leaves room for one.
    hole_d = KNOB_SHAFT_D + 0.6
    hole = cylinder_along('x', 2*BASE, hole_d, [BASE/2, 0, KNOB_Z])
    face_x = face                                     # outer face of the screw tab
    if cb_start < face_x - 1.0:
        cuts = hole + cylinder_along('x', BASE, COUNTERBORE_D, [cb_start+BASE/2, 0, KNOB_Z])
        lead_r = COUNTERBORE_D/2
    else:
        cuts = hole
        lead_r = hole_d/2
    cuts += Manifold.cylinder(CB_CHAMFER+3, lead_r, lead_r+CB_CHAMFER+3).rotate([0, 90, 0]).translate(
        [face_x-CB_CHAMFER, 0, KNOB_Z])
    body -= cuts.rotate([0, 0, KNOB_ANGLE])
    return body.translate([0, 0, SLOT_DEPTH])      # underside at z = 0 for export


def to_trimesh(body):
    mesh = body.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3], faces=np.asarray(mesh.tri_verts))


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    out.mkdir(parents=True, exist_ok=True)
    for name, body in (('F05_Torso_tripod_adapter', spider_adapter()),):
        mesh = to_trimesh(body)
        mesh.export(out/f'{name}.stl')
        print(f'{name}: watertight {mesh.is_watertight}, size {np.round(mesh.extents, 2)} mm, '
              f'volume {mesh.volume/1000:.1f} cm^3')


if __name__ == '__main__':
    main()
