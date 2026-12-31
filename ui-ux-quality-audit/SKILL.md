---
name: ui-ux-quality-audit
description: Audit, test, score, and improve website, app, and game interface quality through real user journeys, responsive layouts, interaction states, accessibility, and reproducible evidence. Use for UI/UX reviews, usability QA, redesign verification, and separate functionality, UI, and UX ratings out of 10.
---
# UI/UX Quality Audit

Evaluate the interface as a user experiences it, not merely as a screenshot or a code diff.

## Workflow

1. **Set scope:** identify the app, its intended users, supported devices and orientations, essential user journeys, and visual/brand constraints. Know whether the user wants an audit only or authorized fixes. For a live app use a test session and synthetic data; do not transact, change settings, or expose private data without permission.
2. **Establish a reproducible baseline:** open the real app using its documented entry point. Record build/commit, operating system, browser/device, viewport (CSS pixels for web), input type, and state. Use existing test tooling; do not install or launch multiple browsers blindly on low-memory hardware.
3. **Complete real journeys:** pick 3–5 representative tasks (first launch/onboarding, core task, recovery, persistence/reload, settings or navigation). Exercise happy and error paths, keyboard and supported touch/controller input. Inspect empty, loading, disabled, validation, error, success, long content and slow network states when relevant. Test that a task actually completes, including persisted results.
4. **Inspect UI:** hierarchy, alignment, spacing, typography/readability, color contrast, component consistency, icon meaning, density, and layout at supported sizes. Compare desktop/tablet/mobile only where supported. Test narrow and wide viewports, resizing, orientation, zoom and long translated text when relevant; inspect actual clipping or unwanted scrolling. Do not replace real evidence with mockups, resized desktop screenshots, or generated images.
5. **Inspect UX:** discoverability, navigation, labels, feedback, recovery, number of steps, accessibility and perceived performance. Check whether a first-time visitor can finish a task with no hints. If only you tested, label it an expert walkthrough, not user research. For a web app follow [references/web-checklist.md](references/web-checklist.md); native apps and games require platform-appropriate checks.
6. **Report and prioritize:** log reproduction steps, expected vs actual result, impact, severity, evidence, and a specific remedy. Use [references/audit-report-template.md](references/audit-report-template.md) and its reproducible 10-point rubric. Clearly separate observed failures from untested or inferred concerns.
7. **Fix only if requested:** keep the established design language, accessibility, functionality, data and responsiveness. Prefer targeted, measurable changes over replacing the whole interface; agree before breaking compatibility or deleting existing functionality. Retest all affected journeys and compare identical baseline conditions. Report any regressions and remaining limitations.

## Evidence requirements

- Attach actual app screenshots, failing test output, logs or exact observations tied to viewport, build, route, and steps. Hide personal data and secrets. Label device emulation as emulation; a real mobile device test is distinct. If you cannot run the app, return a code-only review with unverified runtime findings.
- Severity describes impact, not taste. A blocked essential task or data loss is critical; partial failure with a workaround is major; local friction is moderate; cosmetic polish is minor. Accessibility barriers may be critical or major.
- Rate **functionality, UI and UX separately** with a repeatable rubric. Do not assign a full score to unchecked dimensions; show coverage and make any partial score provisional. An attractive interface cannot compensate for a broken or inaccessible flow.
- Use the optional dependency-free `scripts/score_audit.py` helper on manually reviewed evidence in the documented JSON format. It checks the rating structure and computes transparent scores; it does not inspect an app or certify accessibility.

## Deliver

Provide the three scores (with coverage and confidence), top three actionable issues, tested and untested journeys, before/after evidence if changed, and a release recommendation. Keep raw evidence linked and avoid unsupported claims of WCAG conformance or hardware/device support.
