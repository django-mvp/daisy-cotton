# FS-006 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/008-feedback-components/decisions.md (all of it: the opening, the ten unnumbered decisions, Priorities and D1 to D8)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/008-feedback-components/spec.md (its Clarifications, session 2026-09-26, every question and answer)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/decisions.md ("Alpine in the demo": why the demo loads Alpine.js for the alert's dismiss button; the rest of that file is FS-009's)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/spec.md (its Clarification on whether a bare Cotton and daisyUI page rules out Alpine in the demo; its user story 4 and FR-014, on the README's Alpine note, are in FS-006's `spec.md`; the rest is FS-009's and FS-001's)

Each section below keeps its own numbers. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to the old specification named in the section's "From" line: under "From 008." to old specification 008 (feedback components, written for issue #17), now FS-006, and under "From 001." to old specification 001 (the gallery demo, written for issue #10), now FS-009. "US3-2" is 008's user story 3, scenario 2. A file the text names on its own (`spec.md`, `plan.md`, `research.md`) belonged to that old specification's folder, and "the plan" is its `plan.md`. Where the text names another old specification it uses the old number, without the "FS-" it carried then, because old and new numbers collide: 001 (the gallery demo) is now FS-009, 003 (navigation) FS-003, 004 (layout) FS-004, 005 (actions) FS-002, and 006 and 007 (content display and animated display) both FS-005, so "006's research R3" is section R3 of 006's research, carried into FS-005's research. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue numbers are this repository's. Roadmap items are not cited here: an "R" followed by a number is always a section of research. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 008.

Ambiguities in issue #17 that were resolved while writing the spec, with the reasoning behind each. The short form of every one is in `spec.md` under *Clarifications*.

Clarifications, session 2026-09-26, are each placed under their topic below, in the words the spec recorded them in.

## The alert

From 008.

Clarifications, session 2026-09-26:

- Q: Does the alert keep its Alpine-driven dismiss button and `delay`? → A: Yes, both. Neither works without Alpine.js on the page, and the README already says so. The dismiss button is now drawn by `<c-button>`, has the translatable accessible name "Dismiss", and hides its ✕ glyph from assistive technology. The documentation warns against `delay` on messages the reader has to act on, because the message can disappear before some people have read it.
- Q: Should every alert be announced as urgent? → A: No. The alert keeps daisyUI's `role="alert"` by default, and a caller can pass `role="status"` for a message that should be announced politely. The component emits exactly one `role`.
- Q: How does the alert take daisyUI's direction modifiers? → A: As `horizontal` and `vertical`, each taking either a boolean or a breakpoint name, the convention the navigation and layout groups use. `horizontal="sm"` gives `sm:alert-horizontal`, daisyUI's own responsive pattern.

### The alert keeps its Alpine dismiss and `delay`

The package ships no JavaScript, and the alert's dismiss button and `delay` both run on Alpine.js attributes that the host project's own Alpine picks up. Removing them would break every existing caller for no gain, and the README already documents the requirement. Two things change. The button is drawn by `<c-button>`, as Article XIV requires, and it gets a translatable accessible name with its ✕ glyph hidden, because a bare "✕" is announced as "multiplication x".

`delay` stays because toasts that clear themselves are common and the attribute already exists. An alert that disappears on a timer can fail people who read slowly or use a screen reader, so the documentation warns against it for errors and for anything the reader has to act on, rather than the component refusing it.

### `role` stays `alert`, and callers can change it

daisyUI's markup uses `role="alert"`, which interrupts a screen reader. That suits errors and not much else. A caller-given `role` replaces the default rather than being written as a second attribute, so `role="status"` gives a polite announcement for success messages. The default stays daisyUI's, per tie-break 1.

## Alpine on the gallery's pages

From 001.

Clarification, session 2026-09-26:

- Q: Does "a bare Cotton and daisyUI page" rule out Alpine in the demo? → A: No. Alpine is a script, not a host package. The demo loads it so `alert`'s dismiss button works in the gallery, which is exactly what a project using the component does. The package itself still ships no JavaScript.

### Alpine in the demo

The issue asks for a "bare Cotton and daisyUI page" and also for the docs to say `alert`'s dismiss button needs Alpine. A demo without Alpine would show a dismiss button that does nothing, in a gallery whose job is showing how components behave. Alpine isn't a host package, and loading it is what any project using `dismissible` must do anyway. The package still ships no JavaScript.

From 008.

### D7 — The demo loads Alpine's browser build

The browser check found that no dismiss button worked in the gallery. The demo loaded `https://cdn.jsdelivr.net/npm/alpinejs@3`, which jsDelivr resolves to Alpine's CommonJS build (`dist/module.cjs.js`), and in a browser that throws "module is not defined", so Alpine never started. The spec assumes the demo runs Alpine so the dismissible alert works in the gallery, and FS-009 required it. The URL now names Alpine's browser build, `alpinejs@3/dist/cdn.min.js`, with a test in `tests/test_demo.py` that failed first. It was made directly rather than sent back for another implementation pass: one URL and one test, found during the browser check.

**ADR:** none — a fix to the demo's asset URL.

## Loading

From 008.

Clarification, session 2026-09-26:

- Q: Loading has six mutually exclusive animations. One attribute or six booleans? → A: Six booleans named as daisyUI names them (`spinner`, `dots`, `ring`, `ball`, `bars`, `infinity`), per Article XIII's rule for style modifiers. Unlike the mask's fourteen shapes, all six are plain words. With none given, daisyUI draws the spinner.

### Loading animations are booleans

Article XIII makes style modifiers boolean attributes named as daisyUI names them. The layout group used a single `shape` attribute for the mask, but that was for fourteen shapes with names like `hexagon-2`. The six loading animations are plain words (`spinner`, `dots`, `ring`, `ball`, `bars`, `infinity`), so the general rule applies.

## Colour and accessible names

From 008.

Clarifications, session 2026-09-26:

- Q: Loading, radial progress and skeleton have no daisyUI colour classes. Do they take `variant`? → A: No. Article XIII reserves `variant` for daisyUI's colour modifier, and these components have none. daisyUI colours them with text or background utilities, which pass through `class`.
- Q: What gives loading, progress and radial progress an accessible name? → A: A `label` attribute, the name the swap already uses for an accessible name. Loading defaults to the translatable "Loading". Progress and radial progress have no default, and the documentation says to give one.

### No `variant` on loading, radial progress or skeleton

daisyUI defines no colour classes for these three and colours them with text or background utilities instead. Article XIII defines `variant` as the selector for daisyUI's colour modifier, so a `variant` here would have to invent classes, which FR-003 forbids, or map to utilities, which is a parallel vocabulary tie-break 1 rules out. Callers pass `text-primary` and similar through `class`.

### `label` is the accessible-name attribute

Loading, progress and radial progress convey state only visually, so each needs a name. The swap in the action group already calls its accessible-name attribute `label`, and Article XIII says to reuse an existing name for the same idea. Loading can default to "Loading" because that is always true. A progress bar's meaning depends on the task, so it has no default and the documentation asks for one.

## The radial progress

From 008.

Clarification, session 2026-09-26:

- Q: How are the radial progress's size and thickness set? → A: Through the `--size` and `--thickness` CSS variables daisyUI documents, set by the caller with a class such as `[--size:8rem]`. The component does not take `size`, because Article XIII reserves it for the `xs`–`xl` scale and daisyUI gives radial progress no size class.

### Radial progress sizing through CSS variables

daisyUI sizes the radial progress with `--size` and `--thickness` and has no size classes for it. Article XIII reserves `size` for the `xs`–`xl` scale, so a `size` attribute taking a length would break that promise. Callers set the variables with arbitrary-property classes (`[--size:8rem]`), which pass through `class` with no attribute at all. The component writes `--value` into `style` itself, so a caller's `style` is combined with it rather than overwriting it.

### D3 — The radial progress's value is required with an empty default

FR-020 makes `value` required. It is declared `value=""` and annotated `required`, the pattern the modal's `id` uses, so a page variable named `value` cannot leak in. The gallery preview therefore draws an empty ring, and the values the spec asks the gallery to show are in the `mockup.phone` composition. The visible percentage is written only when a value is given, so the empty preview shows no stray "%".

**ADR:** none — local to the radial progress template.

## The skeleton

From 008.

Clarifications, session 2026-09-26:

- Q: The skeleton's modifier is `skeleton-text`, but `text` on the button and dropdown means "the content". Which meaning wins? → A: Both work. `text` given as a bare attribute adds `skeleton-text` to the slot content. `text` given a string adds `skeleton-text` and renders that string as the content. Either way it is daisyUI's text skeleton, and `text="Loading data…"` reads the way it does on a button.
- Q: Is a skeleton read out by assistive technology? → A: A shape skeleton is not. It is hidden, because it carries no information. A text skeleton is read, because its text is the only thing on screen saying the content is loading.

### The skeleton's `text` does both jobs

daisyUI's modifier is `skeleton-text`, so Article XIII points to a `text` attribute. Elsewhere in the package `text` is the content string (button, dropdown). The two readings don't collide here: a text skeleton always has text content, so `text="Loading data…"` both applies the modifier and supplies the content, and bare `text` applies the modifier to slot content. Each call reads naturally under either expectation.

A shape skeleton is hidden from assistive technology because an empty grey box says nothing. A text skeleton stays readable because its text is the only signal that content is on its way.

## The toast

From 008.

Clarification, session 2026-09-26:

- Q: Does the toast announce its contents? → A: No. The toast is a positioning wrapper with no role of its own. The alerts inside it carry their own roles, and a live region on the wrapper as well would announce each message twice.

### The toast has no live region

A toast only positions its children. The alerts inside already carry `role="alert"` or `role="status"`, which are live regions themselves. Adding `aria-live` to the wrapper would announce each message twice in some screen readers. Messages rendered with the page on first load are not announced by any live region, which is a limit of the platform rather than something the wrapper could fix.

## The tooltip

From 008.

Clarification, session 2026-09-26:

- Q: How does a tooltip reach assistive technology, given that daisyUI's `data-tip` text lives in CSS and is not reliably read? → A: The tooltip text always renders as daisyUI's `tooltip-content` element with `role="tooltip"`, never as `data-tip`. That puts the text in the page, where a screen reader can find it. The component cannot add `aria-describedby` to a trigger it receives as a slot, so `id` goes on the content element and the documentation shows the trigger pointing at it.

### The tooltip renders its text as an element

daisyUI offers two ways to give a tooltip its text: a `data-tip` attribute, drawn by CSS, and a `tooltip-content` element. CSS-generated text is not reliably exposed to assistive technology, so G3 rules out `data-tip`. The component always renders `tooltip-content` with `role="tooltip"`, filled from `tip` or the `content` slot.

Linking the tooltip to its trigger takes `aria-describedby` on the trigger, and the trigger arrives in the slot, where the component cannot touch it. The component therefore puts the caller's `id` on the content element, and the documentation shows the trigger referencing it. That is an exception to Article XIII's "everything else goes to the root", made for the same reason the swap sends control attributes to its checkbox: on the wrapper, the id would be useless.

Escape-to-dismiss, which WCAG 1.4.13 asks of content shown on hover or focus, needs a script. The package ships none, so it is listed as a known limit and left to the project.

### D2 — The tooltip's hint follows its trigger

daisyUI's example puts `tooltip-content` before the trigger. Its CSS only needs the content to be a direct child of the wrapper (research R3), so the order is free, and the component puts the trigger first. A screen reader moving through the page then meets the control before the text that describes it.

**ADR:** none — local to the tooltip template.

## Placement

From 008.

Clarification, session 2026-09-26:

- Q: How is the tooltip's placement named? → A: `placement`, taking one side (top, bottom, left, right) and one alignment (start, center, end), the same shape as the dropdown's. The toast's `placement` works the same way with its own values.

### Placement values

daisyUI calls both the tooltip's and the toast's class groups "placement". Following the dropdown in the action group, each takes one value combining a side or position with an alignment, such as `placement="bottom end"`.

## The gallery

From 008.

### D4 — Where the multi-instance examples live

As 007's D3: the loading indicator inside a button and the tooltip linked to its trigger go into the `mockup.browser` product page, and progress bars, radial progress rings and the skeleton card placeholder into a mobile upload screen in `mockup.phone`, whose slot example held only placeholder text. An alert with an icon and a dismissible alert are shown in the toast's own slot example, which is where an application would put them.

**ADR:** none — follows the approach 006 set for the gallery.

### D6 — `<c-radial_progress>` inside gallery-scanned markup

The gallery's catalog registers a component under its file stem — `radial_progress`, not `radial-progress` — and its unknown-component lint check compares a source tag against that literal set with no hyphen/underscore normalization, so `<c-radial-progress>` inside `mockup.phone`'s `@slot` example reads as a reference to a component that does not exist, even though Cotton itself resolves the hyphen form to `radial_progress.html` at render time and the component's own tests use it freely. `card/index.html`'s existing `<c-hover_gallery>` is the same rule already applied. `mockup.phone`'s composition is written `<c-radial_progress>` for this reason; the README and CHANGELOG still name it `radial-progress`, the display form the gallery and daisyUI's own naming use.

**ADR:** none — a lint tool's known-tags limitation, not a design choice; recorded so the next template that composes with `radial-progress` in scanned markup does not rediscover it.

## How the stories were prioritised

From 008.

### Priorities

Priorities reflect how many adopters need each component. The alert and loading indicator appear in nearly every application (P1). Tooltips, progress bars and toasts appear in most (P2). Skeletons are polish (P3). Progress and radial progress share a story because they show the same thing in two shapes.

## Building and review

From 008.

### D1 — The spec still holds after 001 to 007

Seven features were delivered after this spec landed. Read against their specs: 003, 004 and 006 made the naming rulings this spec already follows (`horizontal`/`vertical` taking a breakpoint, `placement` for placement, `label` for an accessible name), 005 kept `<c-button>`'s `text`, `icon` and pass-through attributes that the alert's dismiss control relies on, and 001 made the demo load Alpine.js. None of them delivers a feedback component or changes a behaviour this spec describes.

**ADR:** none — a check made once for this feature.

### D5 — Design review applied

The review approved the plan with two medium and four low findings, all applied as plan and task edits: a progress bound to `None` emits no value; the radial progress tests its slot after stripping whitespace and writes `aria-valuenow` only with a value; the alert's `delay` goes through `add:0` so only a number reaches `x-init`; the tooltip and toast carry their notes in the description and README rather than template comments. SC-004's "every gallery example" is read as the composed examples: the bare progress and radial progress previews carry only declared defaults, and `label` has none, so they are unnamed by construction and their descriptions tell the developer to type `label`, as the FAB's does for its trigger.

**ADR:** none — local to this feature's templates and gallery entries.

### D8 — Code review applied

The review approved with two medium and two low findings, all verified and all fixed with a test written first: a non-numeric `delay` now adds no timer at all (it used to render an empty argument, which a browser runs as an immediate dismissal); the alert's icon no longer picks up the alert's `class`; the radial progress has tests for a value bound to 0 and for the value attributes surviving custom centre content; and the loading and alert tests no longer pin the English name or the glyph. The tooltip's `content` slot is now tested after stripping whitespace, as the radial progress's slot is. Made directly rather than sent back for another implementation pass: each fix is one line of template and one test.

**ADR:** none — fixes local to this feature's templates.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### The alert

- **The alert takes a `title`**, which none of 008's decisions or research mention. It was added later (CHANGELOG v0.4.0, https://github.com/django-mvp/daisy-cotton/issues/181), and 008's spec was edited to say so in its user story 1. Given a `title`, the alert draws `<div><p class="font-semibold">…</p><div class="text-sm">…</div></div>` after any icon and adds `items-start` to its own classes (`daisy_cotton/templates/cotton/alert.html`, lines 19 and 21). The `text-sm` on the message's `<div>` is in no part of 008. Without a `title` the markup is unchanged (`tests/test_alert.py::TestAlertTitle::test_without_a_title_the_markup_is_unchanged`).
- **`variant` never picks an icon** (008's FR-012 and the edge case on icons say so, but the clarification on keeping the dismiss button and R2 describe daisyUI's markup only). This came later (CHANGELOG v0.2.0, Changed, https://github.com/django-mvp/daisy-cotton/issues/136): an alert with a `variant` used to ask `<c-icon>` for an icon named after it. `alert.html` draws `<c-icon>` only inside `{% if icon %}` (`tests/test_alert.py::TestAlertIcon::test_variant_with_no_icon_draws_no_icon`).
- **`delay` acts only on a dismissible alert** (the clarification on keeping the dismiss button and `delay`, "The alert keeps its Alpine dismiss and `delay`", and 008's FR-013, which says only "under the same condition"). The `x-init` timer is written inside the `{% if dismissible %}` branch, so `delay` without `dismissible` writes nothing (`alert.html`, line 19; `tests/test_alert.py::TestAlertDelay::test_delay_without_dismissible_adds_no_x_init`). The alert worked this way before 008 as well. The `delay` description in the template says "a dismissible alert"; the README does not.
- **`delay` must be a whole number** (D5: "the alert's `delay` goes through `add:0`"; D8). `delay|add:0` gives an empty value for anything that is not a number, and then no timer is written, so the alert stays until dismissed (`alert.html`, line 19; CHANGELOG v0.1.0; `tests/test_alert.py::TestAlertDelay::test_non_numeric_delay_adds_no_x_init`).

### The radial progress

- **With no `value`, the ring writes `style="--value:;"`** and no `aria-valuenow` and no visible text (D3, D5; 008's FR-020 lists `aria-valuenow` without a condition). `daisy_cotton/templates/cotton/radial_progress.html`, line 10, always writes the `--value` declaration and writes the other two only when `value` is not empty (`tests/test_radial_progress.py::TestRadialProgressValue::test_no_value_given_emits_no_aria_valuenow`, `::TestRadialProgressVisibleText::test_no_slot_and_no_value_shows_nothing`).

### Gallery examples

- **Two gallery examples 008 asked for are not shown anywhere** (US2 scenario 6, "a coloured example"; US6 scenario 4, "a text skeleton"). D4 placed the multi-instance examples in the `mockup.browser` and `mockup.phone` entries. `mockup/browser.html` holds one `<c-loading size="sm" />` inside a button, with no colour class, and `mockup/phone.html` holds four shape skeletons and no text skeleton. The loading and skeleton entries' own previews carry only declared defaults, so neither shows a colour or text until the viewer types one.
- **`<c-radial_progress>` is still written with an underscore in `mockup/phone.html`** (D6). https://github.com/django-mvp/daisy-cotton/issues/107 tracks the gallery's linter, which counts only the underscored spelling as a known component.
- **The gallery and Cotton versions have moved on** (research, "Where the evidence comes from"). The lockfile resolves django-cotton 2.10.0 and django-cotton-gallery 1.1.0. R7 still holds in 1.1.0: a preview built from declared defaults is one tag of the component with its slot examples (`django_cotton_gallery/core/preview/tag_builder.py`, `build_default_tag`).

### Browser checks

- **No test in the suite runs a browser** (R9, D7). Dismissing an alert by click and by Enter, its button's focus indicator, the tooltip showing on hover and on keyboard focus, a toast's other alerts staying in place, the names and values the loading indicator, the bars and the rings expose, and a text skeleton being read while shape skeletons are not, were checked once, for the pull request that built them, by axe-core and scripted checks in Chromium against the running gallery (R9); the results are in its description, https://github.com/django-mvp/daisy-cotton/pull/110. That run did not check the `delay` timer, and nothing has since. The suite asserts only what rendered markup shows. `.github/workflows/tests.yml` has no browser step. The one exception is the demo's Alpine URL, which `tests/test_demo.py` checks as markup (D7).
