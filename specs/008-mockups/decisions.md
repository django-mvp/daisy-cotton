# FS-008 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/decisions.md (the opening; "Code mockup lines have no default prefix"; "Mockups lose their imposed layout and literal colours"; D2; D3; D11, D12 and D13 whole, which also stay in FS-004)

004's `spec.md` recorded no clarification about the mockups.

Each section below keeps its own numbers. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to old specification 004 (layout components, written for issue #13), which is now FS-004 for layout and FS-008 for mockups; this folder holds its mockup share. A T-number names a task in 004's task list, and a code such as SPEC-001, ARCH-001, ACC-001 or LAY-001 a finding of the review the decision records. A file the text names on its own (`plan.md`, `spec.md`) belonged to 004's folder. Where the text names another old specification, the number is the new specification that holds it: FS-003 is the navigation components (old specification 003), and an R- or D-number after it is still 003's own, kept in FS-003's research or decisions. An "Article" is an article of `CONSTITUTION.md`. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), and #101 the pull request for the navigation components (FS-003). "Main" means the main branch as it stood when the text was written. Sections about the layout components are kept whole where they also bear on the mockups; the layout components themselves are FS-004. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 004.

Ambiguities in issue #13 resolved while writing the specification, with the reasoning behind each.

## The code mockup's prefix

From 004.

### Code mockup lines have no default prefix

The current `mockup.code.line` defaults `prefix` to `$`, so every output line in a terminal
transcript needs `prefix=""`. daisyUI's markup has no prefix unless one is given, and a line number
or `>` is as common as `$`. No default follows daisyUI and removes the per-line override.

### D2 — The two pre-existing prefix tests change

`tests/test_mockup_code.py` asserts that a line defaults to `data-prefix="$"` and that
`prefix=""` gives an empty `data-prefix`. The approved spec removes the default and emits no
`data-prefix` without a prefix (scenario 6, decisions "Code mockup lines have no default prefix"),
so both tests describe behaviour the spec retires. They are rewritten to the new contract in T005,
not deleted: no prefix gives no `data-prefix`, and an empty prefix gives none either.

**Why:** Article I forbids changing a pre-existing test without a recorded decision. This is it.

**ADR:** none — local to this feature's approved breaking change, recorded in the CHANGELOG.

## Frames, colours and layout

From 004.

### Mockups lose their imposed layout and literal colours

`mockup.phone` hard-codes `text-white` and `bg-neutral-900`, which breaks Article XII and ignores
the active theme. `mockup.window` forces a 20rem centred grid on whatever it frames. Both come out.
The frames keep the semantic-palette border and background daisyUI's own examples use.

### D3 — The phone's display takes base colours

Dropping `text-white bg-neutral-900` leaves the display transparent over daisyUI's black phone
body, where the theme's default text colour is unreadable on light themes. The display carries
`bg-base-100 text-base-content`, the pair `mockup.browser` and `mockup.window` already use, so
content on the screen follows the active theme (scenario 2, Article XII).

**ADR:** none — a styling choice inside one template.

## Review and finishing

From 004.

### D11 — Design review applied

One design review, from three angles, verdict approve with no critical or high findings.

- SPEC-001 → D9. SPEC-002 → the mockups keep daisyUI's content wrapper `<div>`. SPEC-004 → D10.
  ARCH-001 → the drawer's `@trigger` is the opener and the page example no longer repeats it.
  SPEC-005 → T017 reads the indicator example through the gallery's parser.
- SPEC-003 (spec against tool) → D8 states the gap for the drawer's `open`, which goes to the maintainer
  when the pull request is reviewed.
- ACC-001 (voice control and the toggle's name) → recorded in D4 for the pull request's review.
- ARCH-002 (classes built at render time are invisible to a project's own Tailwind build, and the
  CDN build has no `2xl:` variants) predates this feature: `divider` and `button` already build
  classes this way. Not in scope here.

**ADR:** none — a record of review dispositions.

### D12 — Changes made directly while finishing the build

Three changes, each small enough to make directly rather than send back for another implementation pass.

- `drawer`'s `side` and `indicator`'s `items` slots are declared with empty defaults. A named slot
  that is not declared reads a page variable of the same name when the caller gives no slot, so a
  list view's `items` rendered inside every indicator on the page. The slot still wins when given,
  the pattern FS-003 uses for the navbar's sections. Tests for both directions.
- `tests/test_semantic_palette.py` reads every component template for a literal Tailwind shade,
  `white`/`black` or a hex value (SC-005, Article XII). It fails on the phone mockup as it stood on
  main.
- `mask.html` computes its shape and half classes once, through `{% variation … as … %}`, instead of
  repeating both calls in each branch.

**ADR:** none — local fixes inside this feature's templates and tests.

### D13 — Code review applied

One code review, for correctness and against the spec, verdict approve with six low findings, all verified. Fixed
directly, each a line or two:

- LAY-001: a test that the mask's container branch merges `class` and passes attributes.
- LAY-002: `mockup.code` declares `tabindex` with a default of `0`, so a caller's value replaces it
  once instead of producing a duplicate attribute.
- LAY-003: the CHANGELOG says what a project writes to keep the old phone and window layouts, and
  that `mockup.browser` now wraps its content in a `<div>`.
- LAY-004: the `side` and `items` descriptions say an attribute of the same name replaces the slot.
- LAY-005: the literal-colour check's docstring puts an embedded image's own pixels out of scope,
  which covers the mask example's inline SVG placeholder.

LAY-006 (`class` still has no default, so a page variable named `class` reaches the root) applies to
every component in the package, not only this feature's, and belongs in its own change.

**ADR:** none — a record of review dispositions.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

- **`mockup.code.line` declares `class` with no default** (D9 of 004, kept in FS-004: "`class` is declared with `class:merge`, holding the component's base classes, so Cotton merges the caller's classes in and never reads an enclosing component's `class`"; D13, LAY-006). `daisy_cotton/templates/cotton/mockup/code/line.html` declares `<c-vars prefix="" text="" class />`, so a line given no `class` reads a variable named `class` from the page's context into its own class list. The four other mockups declare `class:merge` with their base classes and are not affected.
- **Only the phone has a decorative element to hide** (004's FR-023 and US8 scenario 4, "decorative parts of every mockup ... are hidden from assistive technology"). The phone's camera is a `<div class="mockup-phone-camera" aria-hidden="true">` (`mockup/phone.html`). The window's and the browser's dots are drawn by daisyUI's CSS as `:before` content on the frame, so the templates emit no element for them.
- **The frames carry classes no part of 004 names.** `mockup.browser` and `mockup.window` start their class list with `border border-base-300 bg-base-100`, and `mockup.browser` and `mockup.code` with `w-full` (`mockup/browser.html`, `mockup/window.html`, `mockup/code/index.html`). They are the semantic-palette border and background daisyUI's own examples use ("Mockups lose their imposed layout and literal colours"), and each can be overridden through `class`.
- **The phone's display does not centre its content either** (D3 speaks only of the colours). The display is `mockup-phone-display bg-base-100 text-base-content` around the slot, and CHANGELOG v0.1.0 tells a project to wrap its content in `<div class="grid place-content-center">` to keep the old look.
- **No test runs a browser** (R8). The accessibility run R8 describes loaded axe-core into every gallery entry the feature touched, the mockups' included, but its scripted keyboard walk covered only the drawer, so nothing has checked that a wide code mockup scrolls with the arrow keys; the suite asserts the block's `tabindex` only.
