"""Integrate the four approved STEP masters without modifying their surfaces.

These STEP masters retain arm-root coordinates. Do not recenter them: STL exports
are separately centered on the print bed by integration/export_parts.py.
"""
import hashlib
import json
from pathlib import Path
import cadquery as cq

MASTERS = ('L3_Upper_bone', 'L4_Elbow_fork',
           'L4_Elbow_service_cheek', 'L5_Forearm_bone')


def apply(a):
    root = a.HERE.parents[1]
    replaced = set(MASTERS) | {
        'M4_XM430_case', 'M4_XM430_drive_horn', 'M4_XM430_idler',
        'M4_XC330_T288T_case', 'M4_XC330_T288T_horn', 'M4_XC330_T288T_idler',
        'F3_Exterior_fasteners', 'F4_Exterior_fasteners',
    }
    a.PARTS[:] = [p for p in a.PARTS if p['name'] not in replaced]
    for name in MASTERS:
        master = root / 'Parts' / 'Printable_STEP' / (name + '.step')
        shape = cq.importers.importStep(str(master)).val()
        a.keep(name, int(name[1]), 'print', shape, {
            'source_step': str(master.relative_to(root)),
            'source_sha256': hashlib.sha256(master.read_bytes()).hexdigest(),
            'note': 'Approved STEP master; arm-root coordinates preserved.',
        })

    C, P = a.C, a.Z4
    t = a.loc((C, 6.5, P), a.Z, a.Y)
    vendor = cq.importers.importStep(str(a.HERE/'vendor/XC330.step')).val()
    solids = vendor.Solids()
    assert len(solids) == 15, 'Supplier topology changed; review motor partition.'
    case = cq.Compound.makeCompound([s for i, s in enumerate(solids) if i not in (3, 9, 10)])
    horn = cq.Compound.makeCompound([solids[3], solids[9]])
    idler = solids[10]
    # Compare solids, not the supplier's nested compound mass integral (which
    # also counts non-solid faces). Each vendor solid is assigned exactly once.
    assert len(case.Solids())+len(horn.Solids())+len(idler.Solids()) == 15
    assert abs(case.Volume()+horn.Volume()+idler.Volume()-sum(s.Volume() for s in solids)) < .01
    horn_mass = solids[3].Volume()*.0011 + solids[9].Volume()*.00785
    cap_mass = solids[11].Volume()*.0011 + solids[12].Volume()*.00785
    # Case, idler cap and retaining screw stay fixed. The horn and rear idler
    # belong to the moving fork, preserving J4's original Y shaft line.
    for name, group, shape, mass, note in (
        ('case', 3, case, round(23-horn_mass+cap_mass, 3), 'XC330-T288-T case plus fixed FPX330 idler cap/retainer; allocated mass estimate'),
        ('horn', 4, horn, round(horn_mass, 3), 'XC330 supplied driven horn and axial screw; allocated mass estimate'),
        ('idler', 4, idler, round(idler.Volume()*.0011, 3), 'FPX330-H101 rear idler; buy separately; nominal polymer mass estimate'),
    ):
        a.keep('M4_XC330_T288T_'+name, group, 'purchase', shape.moved(t),
               {'vendor': 'ROBOTIS '+note, 'mass_g': mass})

    # Plug insertion envelopes follow the smaller J4 case, not the old XM430.
    for i, x in enumerate((10., -22.)):
        cq.Solid.makeBox(12, 11.3, 10., (x, -14.65, -16.85)).moved(t).exportBrep(
            str(a.OUT/f'port_4_{i}.brep'))

    cyl = a.cyl
    f3, f4 = [], []
    for dx, dy in ((6, 0), (0, 6), (-6, 0), (0, -6)):
        f3.append(cyl((C+dx, dy, a.Z3+5.5), a.Z, 2.15, 1.7))
    for dz in (-8., 8.):
        x, z = C-22.5, P+dz
        for seat, sign in ((13.3, 1), (-15.8 if dz > 0 else -16.3, -1)):
            f3.append(cyl((x, seat, z), (0, sign, 0), 2.15, 1.7))
        for start in (10., -13.3):
            f3.append(cyl((x, start, z), a.Y, 2.5, .3).cut(
                cyl((x, start-.01, z), a.Y, 1.1, .32)))
    for dx, dz in ((6, 0), (0, 6), (-6, 0), (0, -6)):
        for seat, sign in ((16.5, 1), (-19.5, -1)):
            f4.append(cyl((C+dx, seat, P+dz), (0, sign, 0), 2.15, 1.7))
    for z in (P+27, P+39):
        x = C+4.8
        nut = cq.Workplane('XY').polygon(6, 6.35).extrude(4).val().moved(
            a.loc((x, -18, z), a.X, a.Y))
        f4.append(a.union([
            cyl((x, -28, z), a.Y, 1.5, 16),
            cyl((x, -28, z), a.Y, 3.5, .5),
            cyl((x, -18.5, z), a.Y, 3.5, .5),
            cyl((x, -29.75, z), a.Y, 2.85, 1.75), nut,
        ]))
    for x in (-8., 8.):
        for y in (-22.5, 7.5):
            f4.append(cyl((x, y, a.SMALL_CASE_SCREW_SEAT_Z), (0, 0, -1), 2.15, 1.7).moved(a.xc_roll(a.Z5)))
    for g, items, mass in ((3, f3, 2.6), (4, f4, 5.0)):
        a.keep(f'F{g}_Exterior_fasteners', g, 'purchase', cq.Compound.makeCompound(items), {
            'vendor': 'Checked XC330 elbow fastener envelopes; see Hardware_buying_guide.md',
            'mass_g': mass,
        })


if __name__ == '__main__':
    import design_arm as a
    a.PARTS[:] = json.loads((a.HERE/'manifest.json').read_text())['parts']
    apply(a)
    (a.HERE/'manifest.json').write_text(json.dumps({'parts': a.PARTS}, indent=2))
