# Audit report template

## Scope and environment
- Version/commit:
- URL or app entry point:
- Intended users and supported platforms:
- Browser/OS / device / viewport / input:
- Mode: running app / emulation / physical device / code-only (choose all that apply)
- Account/fixture: synthetic or authorized; do not include credentials.
- Date, permissions and excluded scope:

## Journey results

| Journey | Environment and starting state | Steps and expected result | Observed outcome | Status (pass/fail/not tested) | Evidence |
|---|---|---|---|---|---|
| First use | | | | | |
| Essential task | | | | | |
| Error and recovery | | | | | |
| Save/reload | | | | | |
| Navigation/settings | | | | | |

## Reproducible issues

| ID | Severity | Route/state/device | Steps to reproduce | Expected | Actual | User impact | Remedy and retest | Evidence |
|---|---|---|---|---|---|---|---|---|
| UI-001 | | | | | | | | |

Severity:
- **Critical:** an essential journey is blocked, irrecoverable data loss, or severe accessibility exclusion.
- **Major:** significant task failure or access barrier; workaround or alternative exists.
- **Moderate:** task works but requires unnecessary effort, confusion or inconsistent interaction.
- **Minor:** isolated polish issue without material task impact.

## Scores out of 10

Use five equally weighted dimensions for each category. Each has a score of **2** (tested relevant checks consistently pass), **1** (mixed evidence or material issues), **0** (tested and fails), or **null** (not tested/insufficient evidence). Where a narrow check is inapplicable, substitute an applicable representative check in the same dimension and explain it. Mark the entire dimension unchecked when no valid evidence is available. Do not give an unknown a zero or a free passing score. Record supporting evidence for every numeric rating.

| Category | Five dimensions |
|---|---|
| Functionality | core task completion; validation and error handling; state persistence or recovery; navigation/integration correctness; stability across tested supported environments |
| UI | visual hierarchy; layout and responsiveness; typography/readability and contrast; consistency of components; visible states and polish |
| UX | onboarding/discoverability; navigation and task efficiency; feedback and recovery; input/accessibility; perceived responsiveness |

A complete category score is the sum of its five ratings (0–10). A partial score is the observed sum divided by the possible points tested, multiplied by 10, **only** when at least three dimensions were rated; label it provisional and state X/5 coverage. Otherwise report insufficient evidence. Never average the categories to hide critical defects. Release readiness is a separate judgment: unresolved critical issues block recommendation, even if category scores are high.

Use `scripts/score_audit.py` if available. Prepare JSON with keys `functionality`, `ui`, `ux`, each mapping to exactly five defined IDs. Each ID maps to an object with `rating` (0, 1, 2 or null) and `evidence` (non-empty observation or reason untested). Example for one category:

```json
{
  "ui": {
    "hierarchy": {"rating": 2, "evidence": "Primary action prominent on tested home route"},
    "layout": {"rating": 1, "evidence": "Mobile 360px form clips the submit label"},
    "readability": {"rating": 2, "evidence": "Text contrast measured and readable at zoom"},
    "consistency": {"rating": 1, "evidence": "Two inconsistent menu icon styles"},
    "states": {"rating": null, "evidence": "Loading states not reached"}
  }
}
```

Include the other two categories in the complete JSON. Exact dimension IDs:

- functionality: `core`, `errors`, `persistence`, `navigation`, `stability`
- ui: `hierarchy`, `layout`, `readability`, `consistency`, `states`
- ux: `discoverability`, `efficiency`, `feedback`, `accessibility`, `responsiveness`

Run: `python scripts/score_audit.py ratings.json` relative to the skill directory. The tool is arithmetic and structural validation, not an automatic quality assessment.

## Final recommendation
- Functionality: __/10; coverage __/5; confidence __.
- UI: __/10; coverage __/5; confidence __.
- UX: __/10; coverage __/5; confidence __.
- Top three issues, ordered by impact:
- Before/after evidence and regression checks, if fixed:
- Unverified environments and checks:
- Release recommendation: ready / conditional / blocked / insufficient evidence.
