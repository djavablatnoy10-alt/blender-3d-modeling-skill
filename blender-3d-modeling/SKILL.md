---
name: blender-3d-modeling
description: Create, edit, diagnose, or review actual editable Blender 3D assets, including stylized characters, hard-surface props, topology, materials, rigs, and GLB/FBX delivery. Use for Blender files and mesh geometry, not for standalone 2D illustration requests.
---
# Blender 3D Modeling

Deliver geometry that can be inspected and edited, not a picture that resembles a model.

## Choose the workflow

- **Create or revise:** identify the source reference, asset type, required style, target engine/scale, and deliverable. Preserve original project files. Work on an incremented copy or new project.
- **Review / diagnose:** inspect the actual mesh and relevant reference views; make no changes unless requested. Separate verifiable defects from aesthetic preferences.
- **Convert / deliver:** preserve the editable source, export only the requested assets and verify the imported result.

Use Blender's Python API or an existing authorized Blender tool when direct modeling is needed. Check the installed Blender version and actual file paths. A render, generated image, or image-to-mesh guess is not proof of usable geometry. If tools cannot create or inspect a `.blend` or mesh file, explain the limitation instead of claiming success.

## Geometry-first milestones

1. **Reference and blockout:** match silhouette and scale from front, side and back or three-quarter references. Record any unseen details as assumptions rather than inventing them. Establish axes and intended proportions.
2. **Model the structure:** use separate editable objects where useful (eyes, hair, garments, accessories; mechanical parts), meaningful names/collections, consistent dimensions and intentional thickness. Avoid fused or disconnected accident geometry. For deforming areas, prioritize loops and topology that support articulation.
3. **Inspect before materials:** produce neutral solid/clay views and wireframe from consistent orthographic views. Inspect silhouettes, symmetry where appropriate, normals, edge flow, obvious intersections and gaps. Run the read-only mesh audit below when available. Fix blocking geometry issues before dressing them with lighting.
4. **Materials and UV:** once geometry is accepted, create suitable UVs and material slots. Keep fabric, skin, metal, glass and other surfaces physically distinct; tune roughness/metalness/transmission for their actual material. Respect the target renderer and export limits.
5. **Rigging if requested:** specify intended pose, skeleton, weights and face controls; verify deformation with sample movements. Do not claim rig readiness solely from low polygon count or attractive renders.
6. **Package:** save a versioned editable `.blend`; add requested GLB/FBX and a brief validation report. Reimport into a separate test scene when practical, check axes, scale, parts, materials, and animation. Never overwrite the user's original.

For detailed character/head workflow read [references/character-workflow.md](references/character-workflow.md). For rigging, export, and validation decisions read [references/delivery-checklist.md](references/delivery-checklist.md).

## Read-only mesh audit

`scripts/audit_mesh.py` runs inside Blender's bundled Python without third-party packages. Example (replace the executable and paths):

```sh
blender -b "asset.blend" -t 2 --python-exit-code 1 --python "scripts/audit_mesh.py" -- --output "mesh-audit.json"
```

Use `--object "Exact object name"` (repeatable) for a focused review. Use `--evaluated` for modifier output in addition to the base-mesh reports when needed; expensive modifiers can increase memory usage. The script never saves or modifies the input .blend, and refuses to replace an existing output. Inspect the JSON, then assess the visible model.

The audit measures mesh counts, component counts, loose vertices, boundary/wire and nonmanifold edges, zero-area faces, UV layers, materials, and object scale. Boundaries may be intentional (e.g. open cloth), and disconnected components may be intended. These metrics cannot prove anatomical likeness, correct edge loops, UV quality, zero self-intersections, or deformation quality. Report unverified properties honestly.

## Acceptance summary

State which deliverables were created, which checks actually ran, concrete issues found/fixed, and what remains unverified. If the user requests approval at a milestone, stop there. Never silently replace a requested editable 3D asset with a render.

