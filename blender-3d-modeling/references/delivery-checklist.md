# Asset delivery and validation

## Source project
- Save a new version of the .blend file. Name objects/materials/collections logically.
- Keep editability: retain useful modifiers and source objects; make destructive export preparations only on a duplicate scene or export copy.
- Establish units, axis, origin/pivot, and scale. Apply transforms when the requested export/rig workflow needs it, not universally.
- Inspect mesh topology and evaluate suspicious open edges or merged parts. Use the audit to locate problems, not to judge visual quality.
- Verify UV seams and packing where required, correct normals, texture file access, and material assignments.

## Rigging and animation
If a rig is in scope, verify hierarchy, transforms, bone orientations, compatible weights, deformation around joints, and no unintended mesh clipping in representative poses. Face controls or shape keys need a basic expression test if requested. If absent, explicitly distinguish an editable mesh from a rigged character.

## GLB / glTF
Export a chosen collection/selection, check format support, embedded or referenced textures, material compatibility, normals, scale, and animation clips if needed. Blender-specific procedural shaders may need baking; inspect actual material support instead of assuming nodes will transfer.

## FBX
Confirm target engine conventions, units, forward/up axes, armature/animation options, texture dependencies and import settings. FBX is not a guarantee of equivalent materials or shading.

## Reimport
Import the exported asset into a clean test scene when feasible, not the user's original project. Inspect object counts, dimensions, mesh parts, transforms, UVs, material slots, visible textures, and animations against the source. If the target Unity/Unreal installation is available, verify import there only when requested. A successful export does not establish successful engine import.

Deliver the editable source, requested exchange file, and a short validation summary. Do not claim "game ready" without evidence for the intended target.

