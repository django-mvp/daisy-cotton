# FS-007 research

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/009-form-controls/research.md (all of it: the opening and R1 to R8)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/010-specialised-inputs/research.md (all of it: the opening and R1 to R8)

Each section below keeps its own numbers, and the line under each topic heading says which old specification it came from: 009 (core form controls, written for issue #18) or 010 (specialised inputs, written for issue #19), both now FS-007. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number with no other specification named belong to the old specification of that section: under "From 010.", "US3-5" is 010's user story 3, scenario 5, and "research R2" is 010's R2. A file the text names on its own (`spec.md`, `plan.md`, `research.md`) belonged to that old specification's folder, and "the plan" is its `plan.md`. Where the text names another specification, the number is the current one that holds it, and a section or decision number from it is followed by the old specification it came from: "FS-006 research R7 (from 008)" is section R7 of old 008's research, carried under that number into FS-006's research, and "FS-007 research R4 (from 009)" is section R4 below. A bare "009" names that old specification as it stood. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), #18 and #19 the issues for 009 and 010. In 010's D6 only, R1 to R7 are roadmap items of `docs/ROADMAP.md`; everywhere else an "R" followed by a number is a section of research. The components are named as the text named them: 010 was written before the `form.` namespace, so its `<c-filter>`, `<c-calendar>`, `<c-otp>` and `<c-rating>` are now `<c-form.filter>` and so on (010's D1). What the code does now, where it differs, is in [decisions.md](decisions.md), "Where the code differs".

## Where the evidence comes from

From 009 and 010 (the same paragraph in both).

Evidence behind the plan. Third-party behaviour is cited from what this repository resolves: django-cotton 2.7.2 and django-cotton-gallery 1.0.0 in `.venv/lib/python3.13/site-packages/`, and daisyUI 5.7.46, the build `https://cdn.jsdelivr.net/npm/daisyui@5` serves to the demo.

## daisyUI's class names

From 009.

### R1. daisyUI 5 class names for this feature

Read from the served `daisyui.css` (5.7.46):

| Component | Classes |
|---|---|
| input | `input`, `input-ghost`, `input-{neutral,primary,secondary,accent,info,success,warning,error}`, `input-{xs,sm,md,lg,xl}` |
| textarea | `textarea`, `textarea-ghost`, `textarea-{…eight colours…}`, `textarea-{xs…xl}` |
| select | `select`, `select-ghost`, `select-{…eight colours…}`, `select-{xs…xl}` |
| checkbox | `checkbox`, `checkbox-{…eight colours…}`, `checkbox-{xs…xl}` |
| radio | `radio`, `radio-{…eight colours…}`, `radio-{xs…xl}` |
| toggle | `toggle`, `toggle-{…eight colours…}`, `toggle-{xs…xl}` |
| range | `range`, `range-{…eight colours…}`, `range-{xs…xl}`, `range-vertical` |
| file input | `file-input`, `file-input-ghost`, `file-input-{…eight colours…}`, `file-input-{xs…xl}` |
| label | `label`, `floating-label` |
| fieldset | `fieldset`, `fieldset-legend` (and a legacy `fieldset-label` that daisyUI's class reference no longer lists) |

The eight colours are the same for every control: neutral, primary, secondary, accent, info, success, warning, error. Every class the spec names exists, including `range-vertical`. Only input, textarea, select and file input have a ghost style. `fieldset-label` is left out: daisyUI's own reference names `label` for the description line, so SC-001 does not reach it.

From 010.

### R1. daisyUI 5 class names for this feature

Read from the served `daisyui.css` (5.7.46) and daisyUI's class reference:

| Component | Classes |
|---|---|
| filter | `filter`, `filter-reset` (the options are radio inputs carrying `btn`, so `btn-{neutral,primary,secondary,accent,info,success,warning,error}` and `btn-{xs,sm,md,lg,xl}` apply to them) |
| OTP | `otp`, `otp-joined`, `otp-{neutral,primary,secondary,accent,info,success,warning,error}`, `otp-{xs,sm,md,lg,xl}` |
| rating | `rating`, `rating-half`, `rating-hidden`, `rating-{xs,sm,md,lg,xl}`; items carry `mask` and `mask-star`, `mask-star-2` or `mask-heart`, and on a half rating `mask-half-1` or `mask-half-2` |
| calendar | `cally` (the `react-day-picker` and `vc` classes belong to libraries the spec leaves out) |

Colour on a rating item is a background class. `bg-{variant}` for the eight semantic roles keeps it on the palette (Article XII).

## daisyUI's markup and what its CSS does

From 009.

### R2. daisyUI's markup

From daisyUI's class reference (the `llms.txt` file daisyUI publishes):

- **Input**: `<input type="{type}" class="input {MODIFIER}">`. "If the input contains more than one element, use the `input` class on the parent element": `<label class="input"><span class="label">…</span><input type="text"></label>`. The inner `<input>` carries no class.
- **Select**: `<select class="select {MODIFIER}">` around its options. The wrapped form is the same as the input's, with `select` on the parent.
- **Textarea, file input, checkbox, radio, toggle, range**: the native element carrying the class. The range "must specify `min` and `max`".
- **Label**: a `<span class="label">` inside an input's box, or a `<label class="label">`. The floating form is `<label class="floating-label"><input … class="input"><span>{text}</span></label>`, the field first and the span after it. "Do not add the `input` class to the label."
- **Fieldset**: `<fieldset class="fieldset"><legend class="fieldset-legend">{title}</legend>{CONTENT}<p class="label">{description}</p></fieldset>`, and "the fieldset can have all types of elements as direct children".
- **Checkbox wrapped in a label**, from daisyUI's fieldset examples: `<label class="label"><input type="checkbox" class="checkbox">Remember me</label>`, the control before its text.

### R3. What daisyUI's label CSS does

- `.label` is `display:inline-flex; white-space:nowrap`. A long description or error line does not wrap. That is daisyUI's styling of its own markup; the fieldset's description says a project adds `whitespace-normal` through the named slot when it needs long lines to wrap.
- `.label:is(.input>*, .select>*)` draws the divider between inline content and the field, so start and end content written as `<span class="label">` gets daisyUI's inline-label look with no extra class.
- `.floating-label>span` is positioned over the field and floats while `:focus-within`, or while the wrapper has no `input:placeholder-shown`/`textarea:placeholder-shown`. A `<select>` never matches `:placeholder-shown`, so a floating label around a select always sits in its floated position. Only the span has to be a direct child.
- A floating label around an input that uses `start` or `end` would put the input's own `<label>` wrapper inside the floating `<label>`, and a label inside a label is invalid HTML. The label's description says to float a label only around an unwrapped control.

From 010.

### R2. What daisyUI's CSS does with the markup

- **Filter reset glyph.** `.filter input.filter-reset::after` sets `content: "×"`. `.btn:is([type=checkbox],[type=radio])[aria-label]::after` sets `content: attr(aria-label)` and is more specific (three classes/attributes against two and an element, both in the same daisyUI layer). So a reset with an `aria-label` shows that label, and one without shows "×". With `aria-label="×"` both rules give the glyph, whichever wins, and the accessible name comes from `aria-labelledby`, which takes precedence (spec Clarifications). The option radios show their label the same way: each option carries its label as `aria-label`.
- **Filter hiding.** daisyUI hides the unchecked options once one is checked and shows the reset only then. It selects `input` elements, so a `hidden` `<span>` inside the wrapper is untouched, and a hidden element is out of layout, so `.filter>input:not(:last-child)`'s gap rule does not see it.
- **OTP box count.** `.otp:has(>span:nth-child(n))` sets the width from the position of the last `<span>` child, for n up to 8, and `.otp>span` draws each box. Any extra `<span>` child is counted and drawn as a box. The visually hidden name therefore cannot be a `<span>`, and must come after the input so the boxes stay children 1 to `length`. A `<small class="sr-only">` after the input is not counted, is phrasing content (valid inside `<label>`), and is out of flow.
- **OTP focus and disabled.** `.otp:focus-within` and `.otp:has(>input:disabled)` style the boxes from the input's state, so `disabled` has to be on the input for the disabled look.
- **Rating descendants.** `.rating *` gives every descendant the item's background, size and 20% opacity. Nothing but items can sit inside the wrapper, so the group's name goes on the wrapper as `aria-label`, not as hidden text.
- **Rating state.** `.rating :checked`, `[aria-current=true]` and every item before one of them are drawn at full opacity. `.rating :focus-visible` scales the focused item to 1.1. `.rating .rating-hidden` is transparent and narrow.
- **Calendar.** `.cally` styles Cally's shadow parts (`::part(button)`, `::part(day)`, `::part(selected)`), so daisyUI's styling applies once Cally has upgraded the elements.

## Cally

From 010.

### R3. Cally

Cally is a set of web components (`calendar-date`, `calendar-range`, `calendar-month`), loaded as an ES module from its npm package. Checked against the source of `cally@0.9.2` (`dist/cally.js`), the version the demo and README pin:

- The root reads `value`, `min`, `max`, `locale`, `months`, `first-day-of-week`, `page-by` and `today` as attributes. `months` sets how many months one "next" or "previous" step moves by and how many a range spans. Each `<calendar-month>` shows one month, and `offset="n"` shows the month n after the first.
- The root has `previous` and `next` slots for the paging buttons' content. Cally's button (`function At`) is `<button part="button previous"><slot name="previous">Previous</slot></button>` with no `aria-label` of its own, so the slotted content's text is the button's accessible name and replaces Cally's English default. `pageBy` defaults to `"months"`, which pages by the `months` count, and `<calendar-month>` takes a numeric `offset` (default 0).
- A chosen date is read from the root's `value` in a `change` event. Copying it into a form input takes a few lines of script, which the documentation shows and the package does not ship.

The demo loads Cally in the preview documents from `https://unpkg.com/cally@0.9.2` as a module, beside daisyUI, Tailwind and Alpine in `demo/templates/django_cotton_gallery/_extra_head.html`. The package loads nothing (spec FR-018).

## The values Cotton hands a component, and the template tags

From 009.

### R4. Cotton behaviour this plan relies on

Checked by rendering through the compiler (probe templates, removed afterwards):

- A bare boolean attribute (`checked`, `disabled`, `required`) given to a component and not declared reaches `{{ attrs }}` as a bare attribute: `<c-x name="q" checked disabled required aria-invalid="true">` renders `name="q" checked disabled required aria-invalid="true"`. So the native states pass through with nothing declared (FR-005, FR-009).
- A named slot declared in `<c-vars>` with an empty default (`start=""`) is empty unless the caller fills it, and `{% if start or end %}` chooses the wrapped form (the navbar's pattern).
- `:errors="['a', 'b']"` arrives as a list (probe; Django's `ErrorList` is a `list` subclass whose `__str__` renders HTML, `django/forms/utils.py`, so it never equals its own `stringformat:"s"`). `errors="one"` arrives as a string. `{% if errors == errors|stringformat:"s" %}` tells the two apart, as `form.field` did, and a Django `ErrorList` takes the list branch, iterates its messages and autoescapes each one. An empty list renders nothing.
- A declared name with a default does not fall through to a page variable of the same name: a context carrying `type`, `start` and `errors` leaves the component's own defaults in place (FS-005 research R3, from 006).
- Slot content keeps the whitespace the caller wrote, so `<c-form.textarea>  Hello  </c-form.textarea>` gives the value `  Hello  `. The textarea writes `{{ slot }}` with nothing around it, and the description says the slot is the value exactly as written.
- `<c-form.file-input>` resolves to `file_input.html`, the rule FS-005 (from 007) recorded for `hover_gallery.html`.

From 010.

### R4. Cotton and template behaviour this plan relies on

Taken from FS-007 research R4 (from 009) and this package's existing templates:

- A bare boolean attribute that is not declared reaches `{{ attrs }}` as a bare attribute. A declared one arrives as `True`.
- A declared name with a default does not fall through to a page variable of the same name.
- `:options="[...]"` arrives as a Python list, and `options="..."` as a string.
- The package's `unique_id` tag already generates ids (`dropdown`, `menu`, `table`), so a generated `name` and the filter reset's hidden-label id use it.
- Django's template language cannot build a numeric range or tell a pair from a plain value. The three loops this feature needs (OTP boxes, calendar months, rating items) and the filter's option shapes need a small Python tag each, in `daisy_cotton/templatetags/daisy_cotton.py` beside `variation` and `unique_id`.

## The gallery

From 009.

### R5. The gallery shows one preview per component

As FS-006 research R7 (from 008): gallery 1.0.0 builds each preview as one tag of that component with only declared defaults, `select[…]` props get the variants matrix and boolean props a toggle. A control's bare preview therefore has no accessible name (nothing declared carries one) and no disabled or invalid state (those are pass-through attributes). FS-006 D5 (from 008) settled that reading: SC-003's "every gallery example" is the composed examples, and a bare preview's description tells the developer what to type.

The composed examples go where an application writes them: inside the fieldset's own `@slot` example. A fieldset's `@slot:legend` example fills its legend, and a fieldset nested inside the slot can carry an `id`, a description and errors, which the preview's own fieldset cannot (an `id` default would give every fieldset the same id). The fieldset entry has no `select` prop, so it has no variants matrix and its ids are rendered once.

From 010.

### R5. The gallery

As FS-006 research R7 (from 008) and FS-007 research R5 (from 009): gallery 1.0.0 previews each component once with its declared defaults. `select[…]` props get the variants matrix and boolean props a toggle. The linter reports a `@prop` default that differs from the `<c-vars>` default as an error (`default-mismatch`), so a sample list of options cannot be the filter's preview default. The filter's bare preview is therefore a reset alone. Every composed example (a filter with options, a disabled OTP, a disabled or read-only rating, a calendar with `min` and `max`) goes in the fieldset entry's composition, where FS-007 (from 009) put the labelled, disabled and invalid examples.

## `size` on the input and the select

From 009.

### R6. `size` on the input and the select

HTML has a native `size` on `<input>` (visible width in characters) and `<select>` (visible rows, turning it into a list box). Article XIII gives `size` to daisyUI's size modifier, so the component declares it and a native value such as `size="4"` emits no class and never reaches the element. daisyUI's select does not style the list-box form, and width is a Tailwind class. The descriptions say `size` is daisyUI's scale.

## Accessible names

From 009.

### R7. Accessible names

- A `<label for>` names the control whose `id` matches. A `<label>` wrapping a control names it with the label's text content, including text outside any span. The floating label's `<span>` is inside the `<label>`, so it names the input.
- A wrapped input (`<label class="input">`) is itself a label of its input. Its text (the start and end content, such as "https://") joins the name given by a separate `<label for>`. That is daisyUI's documented markup for inline labels and the spec's (FR-008), so it is recorded rather than worked around.
- `role="switch"` on `<input type="checkbox">` is allowed by ARIA in HTML, and the checked state maps to on and off.
- A `<legend>` names its `<fieldset>` group, and radio buttons in the group are announced within it (US5-4).

From 010.

### R6. Accessible names

- A radio group is a wrapper with `role="radiogroup"` and an `aria-label`. Each radio is named by its own `aria-label`.
- `aria-labelledby` takes precedence over `aria-label` in the accessible-name computation, so the filter reset shows "×" and is announced "Clear filter".
- `role="img"` with an `aria-label` names the whole read-only rating, and its children are presentational. ARIA 1.2 prohibits `aria-label` on a generic `<div>`, so the read-only items carry none. `aria-current` stays because daisyUI's CSS reads it.
- A `<label>` names the input it contains from its text content, including visually hidden text, so the OTP's `<small class="sr-only">` names its input.
- An `<i>` element is generic, so an `aria-label` on `<c-icon>` would be prohibited. The calendar's paging buttons are named by visually hidden text beside an `aria-hidden` icon inside the slotted element.

## Pluralised and numeric strings

From 010.

### R7. Pluralised and numeric strings

Python's gettext only accepts an integer plural count. Whole rating values use `{% blocktrans count %}` ("1 star", "2 stars"). Half values (0.5, 1.5, …) use one non-plural translatable string with the number in it ("1.5 stars"), because plural rules for decimals differ by language and the integer-only count cannot express them. The decimal is written with a point in every locale, which is acceptable for an accessible name. Django's `blocktrans count` raises `TemplateSyntaxError` unless the counter is a number (`django/templatetags/i18n.py`, `BlockTranslateNode.render`), so whole values reach it as ints. The read-only name "`value` out of `max`" is one `{% blocktrans %}` string.

## Checking in a browser

From 009.

### R8. The browser checks

As FS-006 research R9 (from 008): Playwright and Chromium are available locally, CI has no browser step, and the check runs once, when the pull request is reviewed, against the running gallery: axe-core on each touched entry, plus scripted checks.

- Every control in the fieldset composition has an accessible name, and the described ones expose the description and error text as their description.
- Tab reaches each control and shows a focus indicator. Space toggles the checkbox and the toggle, the arrow keys move within the radio group, and the toggle is exposed with role `switch` and its checked state.
- The group of radio buttons is exposed inside a group named by its legend.
- The floating label's text is the input's name.

The bare control previews are unnamed by construction (R5) and are recorded as expected, not as failures. The suite asserts what rendered markup can show: elements, classes, attributes, element order, ids and `for`/`aria-describedby` links.

From 010.

### R8. The browser checks

As FS-007 research R8 (from 009): Playwright and Chromium are available locally, CI has no browser step, and the check runs once, when the pull request is reviewed, against the running gallery: axe-core on each touched entry, plus scripted checks.

- Filter: tab into the group, arrow between options, the others hide once one is chosen, the reset is reachable and announced "Clear filter" while showing "×", a form submits the chosen value and an empty value after the reset.
- OTP: typing and pasting a code fills the boxes, the focus indicator shows, the form submits the code.
- Rating: the arrow keys change the value, the focused item is visibly marked through the mask (spec Edge Cases), a form submits the value, and the clearable rating submits an empty value.
- Calendar: with Cally loaded, the paging buttons are named "Previous" and "Next" and changing the slotted text changes the name, a keyboard user can page, move between days and choose one, with a visible focus indicator, and the two-month example shows consecutive months and pages by two.
- One form holding a filter, an OTP and a rating submits all three values under their names (SC-005).
