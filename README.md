# Javani Creator Skills

**Build better. Measure first. Verify before you ship.**

Three portable, independent Agent Skills for 3D artists, game developers, and UI designers. Originally launched as the Blender 3D Modeling Skill. Built for Codex and Claude Code using the shared `SKILL.md` format.

[Русский быстрый старт](README.ru.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)

## Choose a skill

| Skill | Use it for | Main output |
| --- | --- | --- |
| [Blender 3D Modeling](blender-3d-modeling/SKILL.md) | Editable meshes, characters, props, rigs, export | Geometry-first workflow and a mesh audit |
| [Game Performance Optimization](game-performance-optimization/SKILL.md) | Weak PCs, frame pacing, memory, streaming | Measured bottleneck and a verification plan |
| [UI/UX Quality Audit](ui-ux-quality-audit/SKILL.md) | Real interface flows, accessibility, responsiveness | Prioritized issues with evidence and ratings |

The skills are workflow instructions plus optional utilities, not model weights, game engines, or a replacement for real testing. Each is usable on its own. The skill files themselves require no paid API, but your AI client, Blender, or engine must be available under its own requirements.

## Install

Clone or download the repository. Copy the **entire named skill directory**, including references and scripts, into your client's skill directory.

| Client | Destination | Explicit invocation (example) |
| --- | --- | --- |
| Codex | `~/.codex/skills/<skill-name>/` | `$blender-3d-modeling` |
| Claude Code | `~/.claude/skills/<skill-name>/` | `/blender-3d-modeling` |

On Windows, `~` is the user profile (e.g. `%USERPROFILE%`). Start a new client session if discovery isn't immediate. Official guidance: [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills).

### Optional offline installer (Python 3.10+)

From the cloned repository directory:

```sh
python tools/install_skills.py --client codex --dry-run
python tools/install_skills.py --client codex
python tools/install_skills.py --client claude --skill blender-3d-modeling
```

Without `--skill`, all three are selected. Repeat `--skill` to select several. The installer copies local files only, skips identical installations, refuses to overwrite different existing versions, and performs no network requests. If upgrading a changed skill, back up your existing skill directory outside the client's skills directory before installing again.

## Example requests

```text
Use blender-3d-modeling to create an editable stylized character head
from front and profile references. Show clay and wireframe views.
Stop for approval before body modeling.

Use game-performance-optimization to investigate stutter and memory
pressure in my game on an 8 GB laptop with integrated graphics.
Measure before changing quality, and compare the same scene afterward.

Use ui-ux-quality-audit to test onboarding, navigation, lesson completion
and the mobile layout. Give separate UI, UX and functional scores backed
by observable evidence. Fix the highest-priority issues if requested.
```

## Blender mesh audit

Blender's bundled Python can inspect the current scene without saving or modifying it. Run with Blender on PATH (or its executable's full path):

```sh
blender -b "asset.blend" -t 2 --python-exit-code 1 --python "blender-3d-modeling/scripts/audit_mesh.py" -- --output "mesh-audit.json"
```

Select exact object names with repeated `--object` flags or inspect evaluated geometry with `--evaluated`. Heavy modifiers may consume significant memory. The audit refuses to replace an existing output. It does not prove absence of self-intersections, aesthetic likeness, good deformation, or game readiness.

## Tests

```sh
python tests/test_install_skills.py
python game-performance-optimization/tests/test_frame_report.py
python ui-ux-quality-audit/tests/test_score_audit.py
blender -b --factory-startup -t 2 --python-exit-code 1 --python tests/smoke_test.py
```

The Blender smoke test is an unsaved scene containing a cube, open plane and loose geometry. The game tests exercise the frame-time CSV analyzer, and the UI/UX tests exercise evidence coverage and rating calculations. These fixtures are not benchmarks of a real game or app. Actual gameplay and UI tests still require the target game/app and devices.

## Project structure

```
blender-3d-modeling/
game-performance-optimization/
ui-ux-quality-audit/
tools/install_skills.py
tests/
LICENSE
```

Contributions are welcome. If these skills help, consider starring the repository so other creators can find it.

Licensed under MIT. Created by Javani.

