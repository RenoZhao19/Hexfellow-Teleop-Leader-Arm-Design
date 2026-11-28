"""Render the handed assembly from its exact CAD, without invented geometry.

Run with a Python environment containing CadQuery, after the handed build:
    python CAD_Source/handed/render.py

The default input is out/scene.json beside this script. The canonical B-reps
are tessellated to temporary STL files, and Blender applies each recorded
assembly transform. No manufacturing geometry or pose is changed by rendering.
Blender 4.x must be on PATH (or supplied with --blender-executable).
"""
from pathlib import Path
import argparse
import json
import math
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def render_in_blender(args):
    import bpy
    from mathutils import Matrix, Vector

    manifest = json.loads(args.scene.read_text())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = args.samples
    # Debian's Blender build may omit OpenImageDenoise; rendering must remain
    # reproducible without a GPU or an optional denoiser.
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 5
    scene.render.resolution_x = args.pixels
    scene.render.resolution_y = args.pixels
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.view_settings.exposure = -.5
    world = bpy.data.worlds.new('Neutral studio')
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (.78, .81, .85, 1)
    world.node_tree.nodes['Background'].inputs[1].default_value = .4
    # Camera-visible backdrop stays bright without washing out dark components.
    world_nodes, world_links = world.node_tree.nodes, world.node_tree.links
    visible_background = world_nodes.new('ShaderNodeBackground')
    visible_background.inputs[0].default_value = (.95, .97, 1., 1)
    visible_background.inputs[1].default_value = 2.
    background_mix = world_nodes.new('ShaderNodeMixShader')
    world_camera_ray = world_nodes.new('ShaderNodeLightPath')
    world_links.new(world_camera_ray.outputs['Is Camera Ray'], background_mix.inputs[0])
    world_links.new(world_nodes['Background'].outputs[0], background_mix.inputs[1])
    world_links.new(visible_background.outputs[0], background_mix.inputs[2])
    world_links.new(background_mix.outputs[0], world_nodes['World Output'].inputs[0])

    def material(name, color, metal=0., rough=.4):
        mat = bpy.data.materials.new(name)
        mat.diffuse_color = (*color, 1)
        mat.use_nodes = True
        bs = mat.node_tree.nodes['Principled BSDF']
        bs.inputs['Base Color'].default_value = (*color, 1)
        bs.inputs['Roughness'].default_value = rough
        bs.inputs['Metallic'].default_value = metal
        return mat

    mats = {
        'print': material('Graphite printed structure', (.012, .018, .023), .06, .44),
        'motor': material('Servo casing', (.026, .030, .035), .22, .36),
        'horn': material('Servo horn', (.35, .38, .40), .6, .32),
        'metal': material('Aluminum mast', (.47, .50, .53), .65, .36),
        'hardware': material('Fasteners', (.21, .23, .25), .65, .3),
        'trigger': material('Orange trigger', (.95, .25, .025), .08, .38),
        'faceplate': material('Orange shoulder faceplate', (.62, .21, .055), .1, .42),
        'floor': material('Studio floor', (.80, .82, .85), 0., .85),
    }
    floor_nodes, floor_links = mats['floor'].node_tree.nodes, mats['floor'].node_tree.links
    camera_ray = floor_nodes.new('ShaderNodeLightPath')
    paper = floor_nodes.new('ShaderNodeEmission')
    paper.inputs['Color'].default_value = (.95, .97, 1., 1)
    paper.inputs['Strength'].default_value = 2.
    mix = floor_nodes.new('ShaderNodeMixShader')
    factor = floor_nodes.new('ShaderNodeMath')
    factor.operation = 'MULTIPLY'
    factor.inputs[1].default_value = .82
    floor_links.new(camera_ray.outputs['Is Camera Ray'], factor.inputs[0])
    floor_links.new(factor.outputs[0], mix.inputs[0])
    floor_links.new(floor_nodes['Principled BSDF'].outputs[0], mix.inputs[1])
    floor_links.new(paper.outputs[0], mix.inputs[2])
    floor_links.new(mix.outputs[0], floor_nodes['Material Output'].inputs[0])

    def category(part):
        name = part['name'].lower()
        if part['kind'] == 'print':
            if 'trigger' in name:
                return 'trigger'
            if 'rotating_faceplate' in name:
                return 'faceplate'
            return 'print'
        if part['kind'] == 'stock':
            return 'metal'
        if any(s in name for s in ('screw', 'bolt', 'washer', 'nut', 'fastener', 'insert', 'post_pin')):
            return 'hardware'
        if any(s in name for s in ('horn', 'idler')):
            return 'horn'
        return 'motor'

    geometries = {}
    objects = []
    for part in manifest['parts']:
        path = part['mesh']
        if path not in geometries:
            bpy.ops.wm.stl_import(filepath=path, forward_axis='Y', up_axis='Z', use_facet_normal=False)
            obj = bpy.context.selected_objects[0]
            geometries[path] = obj.data
            try:
                bpy.context.view_layer.objects.active = obj
                bpy.ops.object.shade_smooth_by_angle(angle=math.radians(30), keep_sharp_edges=True)
            except RuntimeError:
                pass
        else:
            obj = bpy.data.objects.new(part['name'], geometries[path])
            scene.collection.objects.link(obj)
        obj.name = part['name']
        obj.matrix_world = Matrix(part['matrix'])
        mat = mats[category(part)]
        if not obj.data.materials:
            obj.data.materials.append(mat)
        obj.material_slots[0].link = 'OBJECT'
        obj.material_slots[0].material = mat
        objects.append(obj)
    bpy.context.view_layer.update()
    bounds = [obj.matrix_world @ Vector(c) for obj in objects for c in obj.bound_box]
    minimum = Vector([min(p[i] for p in bounds) for i in range(3)])
    maximum = Vector([max(p[i] for p in bounds) for i in range(3)])
    center = (minimum + maximum) / 2
    direction = Vector((1, 0, 0) if args.view == 'front' else (1, -.55, .27)).normalized()
    camera = bpy.data.cameras.new('Orthographic assembly camera')
    camera.type = 'ORTHO'
    camera.clip_start = .1
    camera.clip_end = 100000
    obj = bpy.data.objects.new('Camera', camera)
    scene.collection.objects.link(obj)
    obj.rotation_euler = (-direction).to_track_quat('-Z', 'Y').to_euler()
    rotation = obj.rotation_euler.to_matrix()
    across, up = rotation @ Vector((1, 0, 0)), rotation @ Vector((0, 1, 0))
    xs, ys = [p.dot(across) for p in bounds], [p.dot(up) for p in bounds]
    center += across * ((min(xs) + max(xs)) / 2 - center.dot(across))
    center += up * ((min(ys) + max(ys)) / 2 - center.dot(up))
    camera.ortho_scale = max(max(xs) - min(xs), max(ys) - min(ys)) * 1.14
    obj.location = center + direction * 2200
    scene.camera = obj

    def light(name, offset, power, size, color):
        data = bpy.data.lights.new(name, type='AREA')
        data.energy, data.shape, data.size, data.color = power, 'DISK', size, color
        lamp = bpy.data.objects.new(name, data)
        scene.collection.objects.link(lamp)
        lamp.location = center + Vector(offset)
        lamp.rotation_euler = (center - lamp.location).to_track_quat('-Z', 'Y').to_euler()

    # Symmetric lighting makes the front view useful for checking handedness.
    light('Left softbox', (650, 500, 650), 1.15e7, 600, (1., .96, .90))
    light('Right softbox', (650, -500, 650), 1.15e7, 600, (1., .96, .90))
    light('Rear rim', (-450, 0, 600), 1.1e7, 600, (.85, .91, 1.))
    light('Low frontal fill', (800, 0, -100), 3.5e6, 550, (.88, .94, 1.))
    bpy.ops.mesh.primitive_plane_add(size=100000, location=(0, 0, minimum.z - .3))
    floor = bpy.context.object
    floor.name = 'Studio surface'
    floor.data.materials.append(mats['floor'])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = str(args.output)
    bpy.ops.render.render(write_still=True)


def prepare_and_render(args):
    import cadquery as cq

    scene = json.loads(args.scene.read_text())
    scratch = HERE / 'out' / 'render_meshes'
    scratch.mkdir(parents=True, exist_ok=True)
    paths = {}
    for part in scene['parts']:
        path = Path(part['path'])
        if not path.is_absolute():
            path = (args.scene.parent / path).resolve()
        key = str(path)
        if key not in paths:
            mesh_path = scratch / f'part_{len(paths):03d}.stl'
            shape = cq.Shape.importBrep(key)
            if not shape.isValid():
                raise ValueError(f'Invalid render input: {path}')
            shape.exportStl(str(mesh_path), tolerance=.08, angularTolerance=.12)
            paths[key] = str(mesh_path)
        part['mesh'] = paths[key]
    mesh_manifest = scratch / 'scene_meshes.json'
    mesh_manifest.write_text(json.dumps(scene, indent=2))
    for view in args.views:
        target = ROOT / 'Images' / f'Bimanual_symmetric_{view}.png'
        subprocess.run([
            args.blender_executable, '--background', '--threads', str(args.threads),
            '--python', str(Path(__file__).resolve()), '--', '--inside-blender',
            '--scene', str(mesh_manifest), '--view', view, '--output', str(target),
            '--pixels', str(args.pixels), '--samples', str(args.samples),
        ], check=True)
        if not target.is_file():
            raise RuntimeError(f'Blender did not create {target}')
        print(f'Rendered actual CAD: {target}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scene', type=Path, default=HERE / 'out' / 'scene.json')
    parser.add_argument('--inside-blender', action='store_true')
    parser.add_argument('--view', choices=['front', 'overview'], default='front')
    parser.add_argument('--views', nargs='+', choices=['front', 'overview'], default=['front', 'overview'])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--pixels', type=int, default=1600)
    parser.add_argument('--samples', type=int, default=128)
    parser.add_argument('--threads', type=int, default=8)
    parser.add_argument('--blender-executable', default='blender')
    argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
    args = parser.parse_args(argv)
    if args.inside_blender:
        render_in_blender(args)
    else:
        prepare_and_render(args)


if __name__ == '__main__':
    main()
