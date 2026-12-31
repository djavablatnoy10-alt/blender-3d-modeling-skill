# Web UI/UX testing checklist

Use only checks relevant to the declared platform, audience and product; record excluded checks separately from failures.

## Real-browser matrix

- Desktop: one representative browser/OS at a normal and a compact viewport; e.g. 1440x900 and 1280x720 CSS pixels.
- Responsive mobile/tablet, only if supported: start at representative narrow, mid and wide widths; e.g. 360, 768 and 1024 CSS pixels; include relevant portrait/landscape orientation. Also check widths between CSS breakpoints. Respect actual published device requirements.
- Browser zoom at 200% and reflow at a width equivalent to 320 CSS pixels for applicable WCAG 2.2 AA websites. Content requiring two-dimensional layout, such as maps or certain games, can have an exception; ordinary surrounding controls still need testing.
- Explicitly distinguish viewport dimensions, device pixel ratio, emulated device/browser and physical hardware. Touch emulation does not verify a physical phone, its memory or battery.
- Use a temporary QA account, local fixture or read-only data. Never capture passwords, tokens, personal messages or third-party private records; do not store auth state in public repos.

## Interaction pass

- Tab/Shift+Tab reach all intended controls in a meaningful order, with visible and unobscured focus. Enter/Space activate appropriate controls. Dialogs manage focus and return it correctly; Esc closes where expected.
- Check accessible names for inputs, buttons and icon controls, clear labels and instructions, meaningful heading order, error association, status announcements, and alternatives for non-text content.
- Contrast: WCAG AA text generally needs 4.5:1, or 3:1 for large text; relevant non-text UI component boundaries and states generally need 3:1 against adjacent colors. Check actual rendered colors, including overlays and states. Consult criterion exceptions.
- Touch targets: WCAG 2.2 AA criterion 2.5.8 generally requires targets at least 24 by 24 CSS pixels or sufficient separation/another permitted exception; aim for larger, comfortable touch areas.
- No information conveyed only by color or sound. Respect requested reduced motion; verify animations and time limits where appropriate.
- Test slow/offline/error behavior in an authorized test environment. Check pending and success feedback, recoverability, duplicate submissions, reload/back navigation, and keyboard behavior.
- Check console errors and failed network requests during the tested journeys; classify expected cancellation separately from unexpected failures.
- If using an accessibility scanner such as axe, review results and manually verify issues it cannot detect. Automated results alone do not establish WCAG conformance.

## Official references

- [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) (criterion definitions and exceptions).
- [Playwright emulation](https://playwright.dev/docs/emulation) and [accessibility testing](https://playwright.dev/docs/accessibility-testing) (browser automation and scanner limitations).
- [Chrome DevTools device mode](https://developer.chrome.com/docs/devtools/device-mode) (viewport/device simulation and limitations).
