"""Read-only mesh audit for a currently loaded Blender scene."""

import argparse
import json
import math
import sys
from pathlib import Path

import bpy
import bmesh


def components(bm):
    """Count vertex-connected components, including isolated vertices."""
    visited = set()
    count = 0
    for root in bm.verts:
        if root in visited:
            continue
        count += 1
        visited.add(root)
        stack = [root]
        while stack:
            vertex = stack.pop()
            for edge in vertex.link_edges:
                neighbor = edge.other_vert(vertex)
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
    return count


def inspect_mesh(mesh, epsilon):
    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        # Edge counts are mutually exclusive for wire/boundary/>2 linked faces.
        wire = boundary = multi_face = inconsistent_winding = 0
        for edge in bm.edges:
            count = len(edge.link_faces)
            if count == 0:
                wire += 1
            elif count == 1:
                boundary += 1
            elif count > 2:
                multi_face += 1
            elif not edge.is_contiguous:
                inconsistent_winding += 1
        return {
            "vertices": len(bm.verts),
            "edges": len(bm.edges),
            "faces": len(bm.faces),
            "triangles_equivalent": sum(max(len(f.verts) - 2, 0) for f in bm.faces),
            "triangle_faces": sum(len(f.verts) == 3 for f in bm.faces),
            "quad_faces": sum(len(f.verts) == 4 for f in bm.faces),
            "ngon_faces": sum(len(f.verts) > 4 for f in bm.faces),
            "connected_components": components(bm),
            "loose_vertices": sum(not v.link_edges for v in bm.verts),
            "wire_edges": wire,
            "boundary_edges": boundary,
            "edges_with_more_than_two_faces": multi_face,
            "nonmanifold_edges": wire + boundary + multi_face,
            "inconsistent_winding_edges": inconsistent_winding,
            "degenerate_faces_local_area": sum(f.calc_area() <= epsilon for f in bm.faces),
            "uv_layers": len(mesh.uv_layers),
            "material_slots": len(mesh.materials),
        }
    finally:
        bm.free()


def audit_scene(names=(), evaluated=False, epsilon=1e-12):
    all_meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if names:
        lookup = {o.name: o for o in all_meshes}
        missing = sorted(set(names) - lookup.keys())
        if missing:
            raise ValueError("Mesh objects not found: " + ", ".join(missing))
        objects = [lookup[name] for name in dict.fromkeys(names)]
    else:
        objects = all_meshes
    depsgraph = bpy.context.evaluated_depsgraph_get() if evaluated else None
    records = []
    for obj in sorted(objects, key=lambda o: o.name):
        scale = [float(v) for v in obj.scale]
        record = {
            "object": obj.name,
            "scale": scale,
            "has_nonuniform_scale": not (
                math.isclose(abs(scale[0]), abs(scale[1]), rel_tol=1e-6, abs_tol=1e-6)
                and math.isclose(abs(scale[1]), abs(scale[2]), rel_tol=1e-6, abs_tol=1e-6)
            ),
            "has_negative_scale_component": any(v < 0 for v in scale),
            "base_mesh": inspect_mesh(obj.data, epsilon),
        }
        if evaluated:
            eval_obj = obj.evaluated_get(depsgraph)
            eval_mesh = eval_obj.to_mesh()
            try:
                record["evaluated_mesh"] = inspect_mesh(eval_mesh, epsilon)
            finally:
                eval_obj.to_mesh_clear()
        records.append(record)
    return {
        "schema_version": 1,
        "blender_version": bpy.app.version_string,
        "scene": bpy.context.scene.name,
        "mesh_object_count": len(records),
        "local_area_epsilon": epsilon,
        "objects": records,
        "limitations": [
            "Counts are for individual mesh objects, not inter-object intersections.",
            "Open boundaries and disconnected components can be intentional.",
            "This is not a self-intersection, UV quality, visual likeness, or rig deformation test.",
            "Face area threshold is in local mesh units squared.",
        ],
    }


def arguments(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--object", action="append", default=[], dest="names")
    parser.add_argument("--evaluated", action="store_true")
    parser.add_argument("--epsilon", type=float, default=1e-12)
    parser.add_argument("--output", type=Path, help="New JSON file (no overwrite).")
    args = parser.parse_args(argv)
    if not math.isfinite(args.epsilon) or args.epsilon < 0:
        parser.error("--epsilon must be finite and non-negative")
    return args


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    args = arguments(argv)
    report = audit_scene(args.names, args.evaluated, args.epsilon)
    payload = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if args.output:
        with args.output.open("x", encoding="utf-8") as handle:
            handle.write(payload)
        print("Mesh audit written:", args.output)
    else:
        print(payload)


if __name__ == "__main__":
    main()

