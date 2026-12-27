# FS-002 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/005-action-components/decisions.md (all of it: the opening, the nine unnumbered decisions, Priorities and D1 to D9)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/005-action-components/spec.md (its Clarifications, session 2026-09-26, every question and answer)

Each section below keeps its own numbers. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to old specification 005 (action components, written for issue #14), now FS-002: "US2-7" is 005's user story 2, scenario 7. A T-number names a task in 005's task list, and a code such as SPEC-001, DOC-001, TST-001 or ACC-001 a finding of the review the decision records. A file the text names on its own (`spec.md`, `plan.md`, `research.md`) belonged to 005's folder, and "the plan" is 005's `plan.md`. Where the text names another old specification it uses the old number: 004 (layout components) is now FS-004 for layout and FS-008 for mockups, so "004's research R3" is section R3 of 004's research, carried into FS-004's research. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), and #101 and #102 the pull requests for the navigation and layout components (FS-003, FS-004). "Main" means the main branch as it stood when the text was written. Roadmap items are not cited here: an "R" followed by a number is always a section of research. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 005.

Ambiguities in issue #14 that were resolved while writing the spec, with the reasoning behind each. The short form of every one is in `spec.md` under *Clarifications*.

Clarifications, session 2026-09-26, are each placed under their topic below, in the words the spec recorded them in.

## The button

From 005.

Clarification, session 2026-09-26:

- Q: Which of the button's current attributes survive? → A: The ones that name a daisyUI modifier, plus `text`, `icon` and `href`. `full` becomes `block` (daisyUI's name). `align`, `reverse` and `condition` are removed: layout classes pass through `class`, an icon after the text goes in the default slot, and a conditional button is an `{% if %}` around the tag. The removals and the rename are listed in the CHANGELOG.

### The button's non-daisyUI attributes go

- `full` becomes `block`, daisyUI's name for the same modifier.
- `align` sets a flex justification. That is a layout class, so it passes through `class`.
- `reverse` puts the icon after the text. Putting the icon in the default slot does the same with no attribute.
- `condition` wraps the button in an `if`. The caller's template can do that itself.

All four removals follow tie-break 3. They break existing callers, which is acceptable below 0.1.0 as long as the CHANGELOG lists them.

## The dropdown

From 005.

Clarifications, session 2026-09-26:

- Q: How does the dropdown open without script, and how does it tell assistive technology whether it is open? → A: With the popover method daisyUI documents first: the trigger is a button that targets a popover panel. The browser then handles opening by click and keyboard, closing on Escape or a click outside, and reporting the open state, with no script. The trigger stays a `<c-button>`.
- Q: Does the dropdown keep `hover`? → A: No. daisyUI's rules for the popover method allow only the button and the `dropdown` class, and hover-to-open needs the older focus method, which cannot report whether the panel is open. `dropdown-open` and `dropdown-close` are not offered for the same reason. A project that wants hover-to-open overrides the component.

### The dropdown uses the popover method

daisyUI documents three ways to build a dropdown:

- **Popover.** A button targets a popover panel. The browser handles opening, closing on Escape and on an outside click, and tells assistive technology whether the panel is open. The trigger is a real `<button>`, so `<c-button>` can draw it.
- **`<details>` and `<summary>`.** The browser reports the open state, but the trigger must be the `<summary>` element itself. A button inside a summary is invalid HTML, so the trigger would have to copy the button's classes inline, which Article XIV forbids. It also does not close on an outside click without script.
- **CSS focus.** This is what the current component does. The panel shows while focus is inside it. Nothing reports whether it is open, and Escape does not close it without script. It is the only method that supports `dropdown-hover`.

Popover is the only method that meets G3 and Article XIV together with no script, and it is the one daisyUI lists first. The cost is `hover`, `dropdown-open` and `dropdown-close`, which daisyUI's rules tie to the other methods, and placement depends on CSS anchor positioning. A project that wants hover-to-open overrides the component, which is what the README's tie-break 2 prescribes.

## Placement, and classes for an inner surface

From 005.

Clarifications, session 2026-09-26:

- Q: What are the dropdown's placement and the modal's position called? → A: `placement`, daisyUI's own name for both class groups. It replaces the dropdown's `valign` and `halign` and the modal's `position`. A dropdown takes one side and one alignment together, for example `placement="top end"`.
- Q: Which element receives `class` and pass-through attributes when a component has an inner surface (the dropdown panel, the modal box, the swap checkbox)? → A: The root element, per Article XIII. The dropdown panel and the modal box accept extra classes through `content_class`, the name the dropdown already uses for its panel.

### `placement` replaces `valign`, `halign` and `position`

daisyUI calls both class groups "placement". Article XIII asks for daisyUI's name where it has one. Two attributes for one daisyUI concept would also go against tie-break 3. The dropdown takes a side and an alignment in one value, for example `placement="top end"`, because daisyUI's examples combine one of each.

### `content_class` for inner surfaces

Article XIII sends `class` to the root element. The modal box and the dropdown panel are inner elements that callers regularly need to size or style. The dropdown already calls this attribute `content_class`. Article XIII says to reuse an existing name for the same idea before coining one, so the modal uses it too.

## The modal

From 005.

Clarifications, session 2026-09-26:

- Q: Does the modal keep wrapping its content in a card? → A: No. It renders daisyUI's own modal structure, a box with an actions row. It keeps a `title`, which becomes the heading that names the dialog. The card-only slots (`footer`, `footer_end`) and the `icon` attribute go. A project that wants a card inside a modal puts `<c-card>` in the default slot.
- Q: Does the modal keep `size`? → A: No. daisyUI has no modal size modifier, and the constitution reserves `size` for daisyUI's size scale. Width comes from classes on the box.

### The modal drops its inner card

The current modal puts a `<c-card>` inside a transparent modal box, so its attributes are the card's: `title`, `icon`, `footer`, `footer_end`. daisyUI's modal is a box with an actions row. Tie-break 1 (follow daisyUI) and tie-break 3 (fewer attributes) both point to the plain structure. `title` stays because it gives the dialog its accessible name, which G3 needs. `actions` stays because it maps to daisyUI's `modal-action`. A project that wants a card puts one in the slot.

### The modal drops `size`

daisyUI has no modal size modifier. Article XIII reserves `size` for daisyUI's `xs`–`xl` scale, and the current `size` maps to arbitrary maximum widths instead. Width goes through `content_class` on the box.

### D3 — The modal's gallery entry cannot open the dialog from its trigger

The gallery 1.0.0 puts a `@trigger` inside the component's default slot (research R3), so the
modal's trigger sits inside the closed dialog where nothing can reach it. This is already true on
main. Scenario US2-7 asks for each placement, the closable variant and a modal with actions to be
opened from a trigger button in the gallery. The entry does the closest the tool allows: the
`@trigger` annotation shows the trigger's markup, and the `open` toggle shows each placement, the
close button and the actions row rendered. The in-browser check of opening from a trigger,
Escape and focus return runs in the accessibility run instead (T013), against the same template.

**Falls short of US2-7** as written. This goes to the maintainer when the pull request is reviewed.

**Revisit if:** a gallery release renders a trigger outside the component tag.

**ADR:** none — a workaround for one tool version, recorded here and in research R3.

### D4 — `open` shows the dialog without making it modal

`<dialog open>` is the only way to show a dialog from markup alone. The browser then treats it as
non-modal: Escape does not close it and focus is not trapped. The backdrop and the close button
still close it, because both call the dialog's `close()`. Scenario US2-6 asks only that the
modal is already shown, which this does. A project that needs the re-rendered dialog to be modal
calls `showModal()` on load, which is the project's script, not the package's. The `open`
description says so.

**ADR:** none — a property of the HTML element, documented on the prop.

## The swap

From 005.

Clarification, session 2026-09-26:

- Q: Which swap attributes reach the checkbox rather than the wrapper? → A: The control's state and form attributes (`checked`, `disabled`, `name`, `value`) and its accessible name. Everything else goes to the wrapper.

### The swap's control attributes reach the checkbox

The swap's wrapper is a `<label>` and its control is a hidden checkbox. `checked`, `disabled`, `name` and `value` are meaningless on the label and would silently do nothing there, so they go to the checkbox. `label` gives the checkbox its accessible name. Both slots stay in the accessibility tree (daisyUI hides the inactive one visually only), so the label text cannot name the control reliably.

### The swap documents the theme toggle

The theme controller is excluded because it is a class on an input. The most common place adopters use it is on a swap's checkbox, a sun and moon toggle. The swap therefore accepts extra classes on its checkbox, and its documentation shows the toggle. The exclusion and its reason are recorded where adopters will look for the component.

## The FAB

From 005.

Clarification, session 2026-09-26:

- Q: What does the FAB's trigger look like by default? → A: daisyUI's documented FAB trigger, a large circular button. As with the dropdown, `<c-button>` draws the trigger from attributes forwarded to it, and a `button` slot replaces it entirely.

### The FAB trigger is explicitly focusable

daisyUI's FAB opens while its trigger has focus, and its examples use `<div tabindex="0" role="button">` because some browsers do not focus a clicked `<button>`. Article XIV requires the trigger to come from `<c-button>`, so the trigger is a `<c-button>` with `tabindex="0"`, the same approach the current dropdown takes. The implementation should confirm in a real browser that a click opens the FAB.

## Gallery previews and declared names

From 005.

### D5 — Forwarded trigger attributes are typed into the gallery by hand

The dropdown's and FAB's default triggers are drawn from the attributes the caller gives the
component (FR-018, FR-026). The gallery lists only declared props and has no way to prefill the
extra-attributes field, so their previews open with an unlabelled trigger. Declaring `text`,
`icon`, `variant` and the rest on each component to fill the gallery would duplicate half the
button's vocabulary and still leave the other half forwarded. The descriptions tell the viewer
which attributes to type (`text="Options"`, or `icon="bi bi-plus-lg" aria-label="Actions"`).

**ADR:** none — an annotation choice for two components.

### D6 — `class` gets a default too

Design review SPEC-001. Cotton pushes an enclosing component's attributes, its declared `class`
included, into the context its inner components render in. A name declared with no default then
reads that value. On main, `<c-dropdown class="mt-4">` puts `mt-4` on the wrapper and on the
trigger button. For the FAB this would move the trigger away from its actions whenever a project
positions the FAB with a class. Every template this feature touches declares `class` with a
default, its base classes in `class:merge="…"`, and the dropdown and FAB tests assert the
component's `class` is absent from the default trigger.

**ADR:** none — the default-value pattern already used for every other declared name.

## How the stories were prioritised

From 005.

### Priorities

Priorities reflect how many adopters need each component: the button everywhere (P1), the modal and dropdown in most applications (P2), the swap and FAB in some (P3).

## Building and review

From 005.

### D1 — Built on main while two other component pull requests are open

Pull requests #101 (navigation components) and #102 (layout components) are open and unmerged.
This feature branches from main and builds on neither. All three change the README's component
count and list and append to the CHANGELOG, so whichever merges later resolves those lines by
hand. None touches another's templates. #102 narrows the `responsive` tag in the same template tag
module this feature adds `unique_id` to, which is a line-level merge.

**ADR:** none — a sequencing note for concurrent branches, nothing later inherits it.

### D2 — The pre-existing button, dropdown and modal tests are rewritten

`tests/test_button.py` asserts `condition`, which the approved spec removes (FR-011).
`tests/test_dropdown.py` asserts `valign`, `halign`, `full`, `hover`, the `dropdown-content` panel
and the focus-method trigger, all of which FR-017 and FR-020 replace. `tests/test_modal.py`
asserts `position`, `size` and the inner card, which FR-014 and FR-016 remove. Each module is
rewritten to the new contract in its story (T001, T004, T008). T001 also updates the one
expected-markup string in `tests/test_dropdown.py` that asserts the old button classes on the
dropdown's trigger, so the suite is green at the end of US1 and not only at the end of the batch. The behaviours they guarded that
survive (`size` sets the button's size, an undeclared attribute passes through, `class` and
`content_class` land where they should) are asserted again in the new modules.

**Why:** Article I forbids changing a pre-existing test without a recorded decision. This is it.

**ADR:** none — local to this feature's approved breaking changes, recorded in the CHANGELOG.

### D7 — Design review applied

One design review, from three angles, verdict request changes with one high finding.

- SPEC-001 (high) → D6, plan "Empty defaults", T008 and T012 assertions.
- SPEC-002 → D2 and T001 update the dropdown test's expected trigger markup.
- SPEC-003 → the dropdown writes `popovertarget` and `style` after `:attrs`, so a caller's `style`
  cannot remove the anchor. T008 tests it.
- SPEC-004 → the `title` description says it names the dialog when `id` is set.
- SPEC-005 → T013 names the dropdown's gallery URL.
- SPEC-006 → the no-script check asserts on rendered output, not the template source.
- SPEC-007 → dropped the test that a caller's `type` replaces the trigger's.
- Notes folded into T006, T011 and T013: the modal description asks for `title` or `aria-label`
  and says the trigger cannot open an already-shown dialog; the `indeterminate` slot says only a
  project's script sets that state; T013 opens a dropdown inside an open modal. `modal-open` is
  reachable through `class` (SC-001), and `open` covers the same state.

**ADR:** none — a record of review dispositions.

### D8 — Changes made directly while finishing the build

Two changes, each small enough to make directly rather than send back for another implementation pass.

- `button.html` builds its element once, choosing `<a>` or `<button>` from `href`, as the template
  on main did. The first pass had written the whole class list twice, once per branch. The suite, the
  linter and the pre-commit hooks are unchanged by the merge of the two branches.
- `modal.html` writes `id` only when one is given, instead of an empty `id=""` on a modal with no
  id. A test covers it and fails without the fix.

Every acceptance scenario that rendered markup can show has a test. The scenarios that need a
browser (keyboard, Escape, focus return, the gallery entries) are checked in the accessibility run.

**ADR:** none — local edits inside this feature's templates.

### D9 — Code review applied

One code review, for correctness and against the spec, verdict request changes with one high finding, all
findings verified. Each fix was a line or a test, so each was made directly and checked against
the mutation the review reported: every mutation that had survived the suite now fails it.

- DOC-001 (high): the CHANGELOG says that `id` now names the dropdown's panel, and what a custom
  `button` slot trigger must carry. A `<div tabindex="0" role="button">` trigger no longer opens
  anything.
- DOC-002: the CHANGELOG says the modal's `actions` slot moved to the actions row at the foot.
- TST-001 to TST-008: tests for every button modifier, colour and size; the bare native
  `disabled`; the dropdown panel's `dropdown` class; the modal's close form and backdrop class; a
  title with no id; the modal's `class` staying off its close button; the swap wrapper's class; the
  FAB's trigger attributes staying off the wrapper and its child order; and one no-script check
  across all five components.
- TST-009: main's regression test that an undeclared `small` never sizes the button is restored.
- ACC-001: the swap's gallery preview has no `label` until one is typed. The linter rejects an
  annotation default that differs from the `<c-vars>` default, so this is D5's exemption again.
  The `label` description asks for one.

**ADR:** none — a record of review dispositions.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### The modal

- **The modal's template is `cotton/modal/index.html`**, not `modal.html` (D8, "`modal.html` writes `id` only when one is given"). It moved to the place every other component with a directory uses (CHANGELOG v0.3.1, https://github.com/django-mvp/daisy-cotton/issues/182). `<c-modal>` is unchanged, and an override at `cotton/modal.html` still wins, since django-cotton looks there first.
- **The dialog holds no form** (D9, TST-001 to TST-008, "the modal's close form and backdrop class"). The close button and the backdrop are `<button type="button">` elements whose inline `onclick` calls the dialog's `close()` (`daisy_cotton/templates/cotton/modal/index.html`, the `closable` branch and the `modal-backdrop` div). A `method="dialog"` form inside a form around the modal is dropped by the HTML parser, and its button then submitted the outer form (CHANGELOG v0.2.0, Fixed; https://github.com/django-mvp/daisy-cotton/issues/158). 005's FR-015 was already rewritten to say so. `tests/test_modal.py::TestModalCloseMechanics::test_the_dialog_holds_no_form` guards it.
- **`title` names the dialog only when `id` is given** (005's FR-013, US2 scenario 1, the clarification on the modal's card). `aria-labelledby="<id>-title"` and the heading's `id` are written only when both are set (`modal/index.html`, the `<dialog>` tag and the `<h2>`). A title with no id is a visible heading that names nothing, and the `title` description says so (D7, SPEC-004; `tests/test_modal.py::TestModalCloseMechanics::test_a_title_without_an_id_writes_no_labelledby`).
- **The gallery cannot open the modal from its trigger** (005's US2 scenario 7). As D3 records, the entry shows the trigger's markup in its `@trigger` annotation and the dialog through the `open` switch, with `id` set to `demo_modal` by the viewer (`modal/index.html`, the `@description` and `@trigger` lines).

### The dropdown

- **The panel carries default surface classes and the wrapper carries `inline-block`**, which no part of 005 names. The panel is `dropdown`, its placement classes, then `bg-base-100 rounded-box min-w-52 shadow-sm` and `content_class`; the wrapper is a `<div>` whose own class list starts with `inline-block` (`daisy_cotton/templates/cotton/dropdown/index.html`).
- **The template is `cotton/dropdown/index.html`.**
- **A panel as wide as its trigger, and a panel that moves to the side with room, are not offered** (not in 005; https://github.com/django-mvp/daisy-cotton/issues/137 and https://github.com/django-mvp/daisy-cotton/issues/138, both closed as outside the package's scope after a prototype). daisyUI's dropdown has neither setting. The panel is already anchored to its trigger, so a caller gets either through `content_class`: `w-[anchor-size(width)] min-w-[anchor-size(width)]` for the width, `[position-try-fallbacks:flip-block,flip-inline,flip-block_flip-inline]` for the flip.

### The swap

- **The checkbox's extra classes are `input_class`, not `content_class`** (the clarification on inner surfaces names `content_class` for the dropdown panel and the modal box; 005's FR-024 says only that the checkbox accepts extra classes). `daisy_cotton/templates/cotton/swap.html` declares `input_class` and writes it on the `<input>` (`tests/test_swap.py::TestSwapCheckboxAttributes::test_input_class_lands_on_the_checkbox`).
- **The checkbox is not visually hidden** (005's FR-021, "a visually hidden checkbox"). As R8 found, daisyUI removes its appearance and stacks it under the two faces, so it stays a Tab stop; the template writes a plain `<input type="checkbox">` with no hiding class (`swap.html`).
- **The theme toggle is documented in a template comment and the CHANGELOG, not in the gallery entry** (005's FR-024, US4 scenario 7). `swap.html` holds the line `No theme-controller component: it is exactly a swap with input_class="theme-controller" and a value.` as a template comment, which the gallery does not show, and the `input_class` description says only "Extra classes added to the checkbox." CHANGELOG v0.1.0 and `docs/ROADMAP.md` R4 give the recipe.

### Gallery examples

- **Some gallery examples 005 asked for are not in the entries** (US1 scenario 7, an icon-only button; US3 scenario 7, a non-menu panel and a custom trigger; US4 scenario 8, the indeterminate slot; US5 scenario 7, actions with tooltips, the close button and the main action). Named slots that would replace or cover what the preview is meant to show have no example on purpose: the dropdown's `button` slot, the swap's `indeterminate` slot and the FAB's `close` and `main_action` slots each describe their markup instead, since a gallery example in a slot always renders (`dropdown/index.html`, `swap.html`, `fab.html`; `tests/test_dropdown.py::TestDropdownGalleryAnnotations::test_the_button_slot_has_no_example_and_describes_the_contract`, `tests/test_swap.py::TestSwapGalleryAnnotations::test_indeterminate_has_no_example_and_describes_the_script_dependency`, `tests/test_fab.py::TestFabGalleryAnnotations::test_close_and_main_action_have_no_example_and_give_the_markup`). Not shown and not settled: an icon-only button in the button's entry (its slot example is the text "Save", `button.html`), a panel that is not a menu in the dropdown's entry (its slot example is a menu), and actions with tooltips in the FAB's entry (three icon-only actions and a labelled one, `fab.html`). D5 and D9 (ACC-001) record why the dropdown's and FAB's triggers and the swap's `label` must be typed by the viewer.

### Browser checks

- **No test in the suite runs a browser** (R9, D3, D8: "checked in the accessibility run"). Keyboard operation, Escape, focus return, light dismiss and the FAB's focus reveal were checked once while building, by axe-core and scripted keyboard walks against the running gallery (R9, D8), and the suite asserts only what rendered markup shows. `.github/workflows/tests.yml` has no browser step.
