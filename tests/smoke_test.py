"""Run inside Blender with --factory-startup. Creates only an unsaved test scene."""
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "blender-3d-modeling" / "scripts"))
from audit_mesh import audit_scene

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.mesh.primitive_cube_add()
cube = bpy.context.object
cube.name = "AuditCube"
bpy.ops.mesh.primitive_plane_add()
plane = bpy.context.object
plane.name = "AuditPlane"
plane.scale = (2, 1, 1)
mesh = bpy.data.meshes.new("loose")
mesh.from_pydata([(0, 0, 0), (1, 0, 0), (3, 0, 0)], [(0, 1)], [])
mesh.update()
obj = bpy.data.objects.new("AuditLoose", mesh)
bpy.context.scene.collection.objects.link(obj)

before = [(o.name, len(o.data.vertices)) for o in bpy.context.scene.objects if o.type == "MESH"]
report = audit_scene(evaluated=True)
rows = {r["object"]: r for r in report["objects"]}
c = rows["AuditCube"]["base_mesh"]
assert c["vertices"] == 8 and c["quad_faces"] == 6
assert c["nonmanifold_edges"] == 0 and c["connected_components"] == 1
p = rows["AuditPlane"]["base_mesh"]
assert p["boundary_edges"] == 4 and rows["AuditPlane"]["has_nonuniform_scale"]
l = rows["AuditLoose"]["base_mesh"]
assert l["loose_vertices"] == 1 and l["wire_edges"] == 1 and l["connected_components"] == 2
assert rows["AuditCube"]["evaluated_mesh"]["faces"] == 6
assert audit_scene(["AuditCube"])["mesh_object_count"] == 1
assert before == [(o.name, len(o.data.vertices)) for o in bpy.context.scene.objects if o.type == "MESH"]
try:
    audit_scene(["MissingMesh"])
except ValueError:
    pass
else:
    raise AssertionError("Missing object must be rejected")
print("PASS: closed cube, open plane, loose geometry, evaluated mesh, filtering, and unchanged source objects")

