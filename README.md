# Blender 3D Modeling Skill

**Geometry first. Verify before you render.**

A portable Agent Skill for building, reviewing, and delivering real, editable 3D assets with Blender. Designed for Codex and Claude Code's common `SKILL.md` format; no external AI service or API key is required by the skill.

## What it does

- Guides reference-driven modeling: blockout, clean geometry, neutral viewport and wireframe checks, then materials and rigging.
- Covers stylized characters and heads, fabric, accessories, editable props, and GLB/FBX delivery.
- Includes a deterministic, read-only Blender Python mesh audit that checks topology indicators instead of relying on rendered appearances.
- Separates actual checks from assumptions. Preserves original files and respects the user's stage approvals.

This is a workflow skill, not a model-generation neural network, a Blender add-on, or a guarantee of professional-quality anatomy.

## Install

Clone or download this repository. Copy the entire `blender-3d-modeling` folder into your client's personal skill directory.

| Client | Destination | Explicit invocation |
| --- | --- | --- |
| Codex | `~/.codex/skills/blender-3d-modeling/` | `$blender-3d-modeling` |
| Claude Code | `~/.claude/skills/blender-3d-modeling/` | `/blender-3d-modeling` |

On Windows `~` is the user profile (e.g. `%USERPROFILE%`). Restart or start a new client session if discovery is not immediate. Blender and the relevant client must be installed and available under their own access and account requirements.

Official client guidance: [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills).

## Example requests

```text
Use blender-3d-modeling to create an editable stylized character head
from my front and profile references. Show clay and wireframe views.
Stop for approval before body modeling.

Use blender-3d-modeling to audit this .blend and report geometry risks.
Do not modify the original.

Export this approved prop as GLB and verify a fresh reimport.
```

## Run the mesh audit directly

From the repository directory, with Blender on PATH (or use the executable's full path):

```sh
blender -b "asset.blend" -t 2 --python-exit-code 1 --python "blender-3d-modeling/scripts/audit_mesh.py" -- --output "mesh-audit.json"
```

The audit does not save or change the source project. It refuses an existing output path. Select exact mesh names with repeated `--object` flags; add `--evaluated` when checking modifier results. Evaluating heavy modifiers may consume significant memory.

Run the smoke test with:

```sh
blender -b --factory-startup -t 2 --python-exit-code 1 --python tests/smoke_test.py
```

The test uses an unsaved cube, an open plane, and loose geometry. The audit does not detect all self-intersections, prove aesthetic likeness, validate deformation, or guarantee "game ready" status. Use manual inspection and engine round-trip checks where needed.

## Project layout

```
blender-3d-modeling/
  SKILL.md
  references/
    character-workflow.md
    delivery-checklist.md
  scripts/
    audit_mesh.py
tests/
  smoke_test.py
```

Contributions welcome: report a reproducible modeling/validation issue, Blender version, expected outcome, and what the skill actually produced. Do not include private models or credentials.

Licensed under the MIT License.

