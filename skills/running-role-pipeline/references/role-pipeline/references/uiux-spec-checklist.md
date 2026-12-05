# UX specification checklist (ui-ux-developer-subagent)

Open at step 4 (matrix, accessibility) and step 6 (tool access, evidence).

## Flow-and-state matrix
Rows: each screen, component or flow step mapped to requirement ID. Columns: default, loading, empty, error, offline, partial, success, permission-denied, validation, destructive-confirm, recovery. Each cell: specified / not applicable (why) / unverified.

## Responsive
Breakpoints and reflow behaviour per layout. Verify reflow at 320 CSS px width and 400% zoom without two-dimensional scrolling.

## Accessibility (target WCAG 2.2 AA unless the product contract says otherwise)
- Keyboard: full operability, logical order, no traps
- Focus: visible, never obscured by sticky UI, managed on route and modal changes
- Semantics: name, role, value; landmarks; headings; labels; error identification and association
- Screen readers: announcements for dynamic content, status messages
- Contrast: 4.5:1 text, 3:1 large text and UI components
- Target size: at least 24x24 CSS px or spaced equivalent
- Motion: `prefers-reduced-motion` alternative, no flashing content
- Zoom and text spacing resilience

## Content
Interface copy per state. Flag localization, truncation, pluralization, date/time formats, RTL.

## Design-system reuse
List tokens and components reused; list every deviation with rationale.

## Tool access and evidence
Before Figma or similar: confirm authenticated session and permission for the named file/node. Record file and node IDs or screenshots. Label each state designed or unverified. Mock-ups are never proof of running behaviour.

## Acceptance checks for engineering
Reproducible steps for usability, accessibility and visual-regression checks, tied to requirement IDs.
