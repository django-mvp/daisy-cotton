# FS-007 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/009-form-controls/decisions.md (all of it: the opening, the eleven unnumbered decisions, Priorities and D1 to D11)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/010-specialised-inputs/decisions.md (all of it: the opening, the thirteen unnumbered decisions, Priorities and D1 to D7)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/009-form-controls/spec.md (its Clarifications, session 2026-09-26, every question and answer)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/010-specialised-inputs/spec.md (its Clarifications, session 2026-09-26, every question and answer)

Each section below keeps its own numbers, and the line under each topic heading says which old specification it came from: 009 (core form controls, written for issue #18) or 010 (specialised inputs, written for issue #19), both now FS-007. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number with no other specification named belong to the old specification of that section: under "From 010.", "US3-5" is 010's user story 3, scenario 5, and "research R2" is 010's R2. A file the text names on its own (`spec.md`, `plan.md`, `research.md`) belonged to that old specification's folder, and "the plan" is its `plan.md`. Where the text names another specification, the number is the current one that holds it, and a section or decision number from it is followed by the old specification it came from: "FS-006 research R7 (from 008)" is section R7 of old 008's research, carried under that number into FS-006's research, and "FS-007 research R4 (from 009)" is section R4 below. A bare "009" names that old specification as it stood. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), #18 and #19 the issues for 009 and 010. In 010's D6 only, R1 to R7 are roadmap items of `docs/ROADMAP.md`; everywhere else an "R" followed by a number is a section of research. The components are named as the text named them: 010 was written before the `form.` namespace, so its `<c-filter>`, `<c-calendar>`, `<c-otp>` and `<c-rating>` are now `<c-form.filter>` and so on (010's D1). What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 009.

Ambiguities in issue #18 that were resolved while writing the spec, with the reasoning behind each. The short form of every one is in `spec.md` under *Clarifications*.

From 010.

Ambiguities in issue #19 that were resolved while writing the spec, with the reasoning behind each. The short form of every one is in `spec.md` under *Clarifications*.

From 009 and 010.

Clarifications, session 2026-09-26, are each placed under their topic below, in the words the spec recorded them in.

## The `form.` namespace

From 009.

Clarification, session 2026-09-26:

- Q: Are the new components grouped under a `form.` prefix, as `form.field` was? → A: Yes. Every form component sits under `form.`, named after its daisyUI component: `<c-form.input>`, `<c-form.textarea>`, `<c-form.select>` and so on. A project's form markup then reads as one family, and the names cannot collide with a project's own `input` or `label` components.

### The `form.` namespace

Every form component sits under `form.`, named after its daisyUI component: `<c-form.input>`, `<c-form.label>`, `<c-form.fieldset>` and so on. The maintainer asked for this on seeing the built components, so a project's form markup reads as one family and names such as `input` and `label` stay free for the project. The templates live in `templates/cotton/form/`, the directory `form.field` used.

### D11 — The form components move under `form.`

On seeing the built components the maintainer asked for every form component to sit under a `form.` namespace (`<c-form.input>`, `<c-form.textarea>`). The spec's clarification and the naming decision now say so, and all ten templates move to `templates/cotton/form/`. Only the names change. Markup, attributes and slots stay as reviewed, so the change is a rename with its callers, and the flat names stop resolving.

**ADR:** none — a naming ruling recorded in the spec and in "The `form.` namespace" above.

From 010.

### D1 — The spec read against the nine specifications before it, and the `form.` namespace

Nine features were delivered after this spec landed. Read against their specs, one changes what this spec says. On seeing FS-007's core controls built, the maintainer asked for every form component to sit under a `form.` namespace, so a project's form markup reads as one family, and FS-007's decisions record it ("The `form.` namespace", D11 from 009). This spec was written before that ruling and names `<c-filter>`, `<c-calendar>`, `<c-otp>` and `<c-rating>`. All four belong to the same daisyUI data-input group as FS-007's core controls, and the spec itself describes them as building on those controls. So they are `<c-form.filter>`, `<c-form.calendar>`, `<c-form.otp>` and `<c-form.rating>`, with their templates in `templates/cotton/form/`. Only the names change. The calendar goes with the others because daisyUI files it in the same group and a project would look for it there.

The other features change nothing here. FS-004's `<c-mask>` still names the mask classes `shape`. FS-002's swap still splits its wrapper and checkbox and takes `input_class`. FS-006's loading and FS-005's components still name themselves with `label`. FS-007 (from 009) delivered the fieldset and legend this spec's filter, OTP and rating sit in, and settled the attribute rule D2 applies.

**ADR:** none — the namespace ruling is already recorded in FS-007's decisions (from 009) and applied here as written.

## No component draws a whole field

From 009.

Clarification, session 2026-09-26:

- Q: Which `form.field` attributes have no direct replacement? → A: `hide-label` becomes `class="sr-only"` on the label. `wrapper-class` becomes `class` on the fieldset. `prelabel` and `postlabel` become the `start` and `end` slots of the input or select. The asterisk `form.field` added after a required control's label is dropped: the control's own `required` attribute tells assistive technology, and a project that wants a visible marker writes it in the label text. The CHANGELOG lists each one.

### `form.field` is removed rather than kept alongside

`form.field` renders daisyUI's fieldset, label and one of seven controls from a single tag, switching markup on `type`. The README's first scope rule gives each base daisyUI component one Cotton component and nothing else, so a component that combines three of them has no place here. Keeping it as a convenience beside the new components would also go against tie-break 3 (fewer attributes) and tie-break 2 (leave composition to the project). The package is below 0.1.0, so the removal is acceptable with a CHANGELOG entry that shows the replacement for every case.

### Attributes that do not carry over

- `hide-label`: a visually hidden label is `class="sr-only"` on `<c-form.label>`, a Tailwind class the project already has.
- `wrapper-class`: the fieldset is now its own component, so its `class` does this.
- `prelabel` and `postlabel`: the `start` and `end` slots, which also take icons and keyboard hints.
- The required asterisk: dropped. daisyUI has no such marker, and the control's `required` attribute is what assistive technology reads. A visible marker is text the project writes.

### D4 — `form.field` is removed last

The removal is P1, but its CHANGELOG examples use every control, and an example may only use components that exist. So US3 is built after US6, in the same pull request as the components that replace it. The `Added` line listing the first 21 components keeps `form.field`, and the new `Removed` entry says where it went. Nothing has been released yet, so both entries describe the same unreleased version. ADR 0001's list of components that call `<c-icon>` drops `form.field`, which never called it.

**ADR:** none — ordering and a documentation edit local to this feature.

### D8 — The removal test asserts against django-cotton's fallback path, not the primary one

`<c-form.field />` compiles to `{% cotton form.field %}`, which django-cotton resolves by trying `cotton/form/field.html` and, on `TemplateDoesNotExist`, a fallback `cotton/form/field/index.html` — the second lookup is the one whose exception actually propagates, since the first is caught internally. Both paths contain `form/field`, so the test's `pytest.raises(..., match="form/field")` passes either way and does not need to name the fallback path specifically; recorded so a future edit to django-cotton's own fallback behaviour is understood as the reason this test's failure mode would change, not this package's.

**ADR:** none — an upstream library's internal resolution order, not a design choice made here.

### D9 — Two `form.field` tests had no direct CHANGELOG example and got one extra line each

Mapping every `tests/test_form_field.py` test to a CHANGELOG example (SC-004) left two genuinely uncovered by the ten required cases: rich label content (a badge inside the label text) and a check-style control (checkbox/radio/toggle) that also carries help text. Neither is a new behaviour — `<c-form.label>`'s default slot already accepts markup, and `<c-form.fieldset>` already renders no `legend` unless given one — so each got the one extra before-and-after line the spec allows for an unmapped case, rather than a new component capability.

**ADR:** none — a documentation-mapping choice, not a design change.

## Labels and the legend

From 009.

Clarifications, session 2026-09-26:

- Q: How is a control's visible label tied to it, now that no single component draws both? → A: By `<c-form.label>`, in one of daisyUI's documented forms. Above a control it is a `<label class="label">` pointing at the control's `id` with `for`, the pattern daisyUI's fieldset examples use. Around a checkbox, radio or toggle it wraps the control and its text. With `floating` it becomes daisyUI's floating label, wrapping a text input, select or textarea. A wrapping label needs no `id`.
- Q: What is a fieldset's legend for, and does it name a single control? → A: The legend names a group of controls, such as a set of radio buttons or an address block. It does not name a control inside it for assistive technology, so a fieldset holding one control still gives that control a `<c-form.label>`. The documentation and the gallery show both shapes.

### Labels come from `<c-form.label>`, in daisyUI's three shapes

daisyUI uses the `label` class in three places: a `<label>` above a control inside a fieldset, a `<label>` wrapping a checkbox and its text, and a `<span>` inside an input's box. It uses `floating-label` for the floating form. The first two and the floating form are all a `<label>` element, which is what ties text to a control for assistive technology (G3), so `<c-form.label>` covers them.

The inline form is a `<span>`, not a `<label>`, and it sits inside the element that carries the `input` class. A `<label>` there would nest one label inside another, which is invalid. So the inline form is content in the input's `start` or `end` slot, and the documentation shows it written as daisyUI writes it.

### The legend does not stand in for a label

daisyUI's simplest fieldset example puts a single input under a legend with no label. A legend names the group, not the control inside it, so a screen reader announces that input with no name. The documentation keeps the legend for groups (a radio set, an address) and gives every control its own `<c-form.label>`. This costs one more tag per field and is what G3 asks for.

## Help text, errors and the invalid state

From 009.

Clarifications, session 2026-09-26:

- Q: Where do `form.field`'s help text and errors go? → A: To the fieldset. `description` renders daisyUI's description line, and `errors` takes a string or a list of strings and renders them as error-coloured description lines. When the fieldset has an `id`, the description and the errors get ids derived from it, so a control can point at them with `aria-describedby`. The documentation shows that link in every example with help text or errors.
- Q: How does a control show that it is invalid? → A: The caller sets `variant="error"` for daisyUI's error colour and passes `aria-invalid="true"`, which reaches the control like any other attribute. The control does not infer either from the fieldset, so each attribute keeps one predictable meaning. The gallery shows the invalid state for every control.

### Help text and errors belong to the fieldset

daisyUI describes a fieldset as a legend, content and a description line, which is where `form.field` put its help text and errors. Putting `description` and `errors` on the fieldset keeps them in daisyUI's structure. `description` is daisyUI's own word for the line. `errors` keeps `form.field`'s name and its acceptance of a string or a list, so upgrading code changes as little as possible.

Linking the messages to the control needs an id on each message. The fieldset cannot know which control it holds, so it derives the ids from its own `id` and the caller names them in the control's `aria-describedby`. That keeps every component to plain values and one job each.

### The invalid state is set on the control by the caller

`form.field` switched the control to its error colour and set `aria-invalid` whenever it had errors. Once the fieldset and the control are separate components, the fieldset cannot reach into its slot to change the control. Inferring it any other way would need shared state between components. The caller already knows when a field is invalid, so it sets `variant="error"` and `aria-invalid="true"` on the control. Both are ordinary attributes with their usual meaning.

### D3 — The errors share one element and one id

The spec gives the errors a single derived id. A list of messages renders as one line each, so the lines sit inside one `<div>` carrying `<id>-errors`, and a control names all of them with that one id in `aria-describedby`. The alternative, one id per line, would make the caller's `aria-describedby` depend on how many errors there are.

**ADR:** none — local to the fieldset template.

## The text input and the select

From 009.

Clarifications, session 2026-09-26:

- Q: What do the text input's and the select's `start` and `end` slots do? → A: They put content inside the control's box, before or after the field: daisyUI's inline label (`<span class="label">https://</span>`), an icon or a `<kbd>` hint. When either is filled, the component uses daisyUI's wrapped form, with the control's classes on a wrapping `<label>`. `start` and `end` already name the navbar's sections, so the names are reused rather than coined.
- Q: Which element receives `class` and which receives the other attributes when an input or select is wrapped? → A: `class` goes to the element that carries daisyUI's `input` or `select` class, which is the wrapper when there is one. Every other attribute (`name`, `value`, `id`, `required`, `aria-*` and the rest) goes to the `<input>` or `<select>`, where it has an effect.

### `class` and the other attributes split on a wrapped input

Article XIII sends `class` to the root element and everything else through `attrs`. When the text input or select is wrapped, the root is the `<label>` that carries daisyUI's `input` or `select` class, which is where layout classes such as `w-full` must go. Form attributes (`name`, `value`, `required`, `id`) do nothing on a label, so they go to the control. FS-002 made the same split for the swap's wrapper and checkbox.

### `start` and `end` for the slots

daisyUI has no name for the content inside an input's box. Article XIII says to reuse an existing name for the same idea before coining one. The navbar already uses `start` and `end` for content at either side of it.

## The toggle and the range

From 009.

Clarifications, session 2026-09-26:

- Q: Is the toggle announced as a checkbox or a switch? → A: As a switch. It renders a checkbox with `role="switch"`, so assistive technology reports "on" and "off", which is what a toggle looks like it does.
- Q: daisyUI says a range must have `min` and `max`. What if the caller gives neither? → A: The range defaults them to 0 and 100, the browser's own defaults, so the rendered markup always meets daisyUI's rule.

### The toggle is a switch

A toggle looks like an on-off switch, and assistive technology has a role for that. `role="switch"` on the checkbox makes screen readers say "on" and "off" rather than "checked", which matches what sighted users see. It is valid on a checkbox and needs no script.

### The range defaults `min` and `max`

daisyUI's rules say a range must have both. The browser's own defaults are 0 and 100, so emitting them when the caller gives none changes nothing a user sees and keeps the markup within daisyUI's rules.

## Which attributes reach the control in the specialised inputs

From 010.

Clarification, session 2026-09-26:

- Q: Which OTP, rating and filter attributes reach the input rather than the wrapper? → A: The control's state and form attributes (`id`, `name`, `value`, `required`, `disabled`, `autofocus`, `form`) and its accessible name. Everything else goes to the wrapper, per Article XIII. Where #18 settles a different list for the core controls, these components follow #18.

### Control attributes reach the input

The OTP's root is a `<label>` and the rating's and filter's roots are `<div>` elements. `name`, `value`, `required`, `disabled` and the rest do nothing there and would be silently dropped, so they go to the input or radios. This is the same split FS-002 made for the swap. Where #18 settles a different list for the core controls, these components follow #18, so all form controls in the package behave the same way.

### D2 — Which attributes reach the control

The spec's clarification lists `id`, `name`, `value`, `required`, `disabled`, `autofocus` and `form` for the control and sends everything else to the wrapper, "where #18 settles a different list for the core controls, these components follow #18". FS-007 (#18) settled that for a single control `class` goes to the element carrying daisyUI's class and every other attribute goes to the control. The OTP is a single control, so it follows FS-007 (from 009): `class` on the `<label class="otp">`, everything else on the `<input>`. Acceptance scenario US3-5's "any other attribute lands on the label" reads accordingly.

009 has no group component, so it settles nothing for the filter and the rating. For them the spec's own list stands, adjusted for a group of radios: `name`, `value`, `required`, `disabled` and `form` are declared and written on every radio (`value` checks the matching one), and everything else, `id` included, goes to the wrapper through `attrs`. An `id` cannot be repeated on every radio, and `aria-describedby` from a fieldset's description belongs on the group. `autofocus` is left to pass through to the wrapper rather than picking a radio for it, since which radio should take focus depends on the page.

**ADR:** none — follows FS-007's rule (from 009) and the spec's own clarification.

## Naming the specialised inputs

From 010.

Clarification, session 2026-09-26:

- Q: How is each input labelled? → A: `label` names the control for assistive technology. On the OTP it renders as visually hidden text inside daisyUI's `<label class="otp">`, with the translatable default "Verification code". On the rating and the filter it names the radio group. A visible label comes from the fieldset legend #18 provides, and then `label` is left out.

### D3 — Where the hidden names go

daisyUI's CSS constrains where visually hidden text can sit. The OTP counts its `<span>` children to size itself and draws each one as a box, so its name is a `<small class="sr-only">` after the input. The rating styles every descendant as an item, so its group name is an `aria-label` on the wrapper. The filter's reset keeps `aria-label="×"` because daisyUI draws a radio button's text from its `aria-label`, and takes its announced name from a `hidden` span through `aria-labelledby`, as the spec describes. The calendar's paging buttons are named by hidden text beside an `aria-hidden` icon, because an `aria-label` on the icon's `<i>` element is not allowed by ARIA. Research R2 and R6 give the CSS and the rule for each.

**ADR:** none — local to these four templates.

## The validator

From 010.

### Validator has no component

daisyUI's validator is a class added to an input, select or textarea, plus a hint element beside it. It changes how another control looks, so under the README's scope rule it gets no component. A project adds the class through the control's own class attribute, and the OTP exposes `input_class` so its inner input can take it.

## The filter

From 010.

Clarifications, session 2026-09-26:

- Q: How are a filter's options given? → A: As a list through `:options`. Each entry is either a value, which is also its label, or a (value, label) pair, the same shape as a Django `choices` list. `value` selects one. Components take plain values, so a caller can pass a form field's choices without the component knowing about forms.
- Q: Which of daisyUI's two filter structures does `<c-filter>` emit? → A: The one without a `<form>`, where the reset is a radio button carrying `filter-reset`. The other structure makes the filter a `<form>` with a reset input. A form cannot sit inside another form, and a reset input clears every field in its form, so that structure breaks the most common place a filter lives: inside a larger search or list form.
- Q: What is the filter reset called, given daisyUI shows it as "×"? → A: It still shows "×", and assistive technology reads the translatable name "Clear filter". A daisyUI button built from a radio input draws its visible text from the input's `aria-label`, so the reset keeps `aria-label="×"` for the glyph and takes its accessible name from a visually hidden "Clear filter" through `aria-labelledby`, which takes precedence. `reset_label` replaces the hidden name.
- Q: Which button classes does the filter pass to its options? → A: `variant` and `size` only, as `btn-{variant}` and `btn-{size}`. Other button styles go through a project override (tie-break 3).

### The filter uses daisyUI's structure without a form

daisyUI documents the filter as a `<form>` with a reset input, or as a `<div>` whose reset is a radio carrying `filter-reset`. A filter usually sits inside a larger form: a search box, a list's other filters, a submit button. HTML forbids nested forms, and a reset input inside a form clears every field in it, not just the filter. The `<div>` structure works in every place a filter goes, including a form of its own that the project writes around it.

### The filter reset shows "×" and is named "Clear filter"

daisyUI draws a radio-input button's text from its `aria-label`, so the glyph "×" has to live in `aria-label`. On its own that makes the accessible name "×", which screen readers read as "times" or "multiplication sign". `aria-labelledby` takes precedence over `aria-label` when the browser computes an accessible name, so pointing it at a visually hidden "Clear filter" gives a proper name without changing what is drawn. The implementation should confirm in a browser that the glyph still shows and the name is read.

### Filter options arrive as a list

The README says components take plain values and leave wiring to Django to the project. A list of values, or of (value, label) pairs, is plain data, and it is the same shape as a Django `choices` list, so a caller can pass `form.fields["status"].choices` without the component importing anything from forms. Child components per option were rejected: Cotton does not pass a parent's attributes to its slot content, so every option would have to repeat the group's `name`.

### The filter passes only `variant` and `size` to its buttons

The filter's options are radio inputs carrying daisyUI's `btn` class, not buttons, so `<c-button>` cannot draw them and Article XIV does not apply. Colour and size are the two things most filters change, and they already have names under Article XIII. The other button styles would add five attributes for rare uses, and tie-break 3 sends those to a project override.

## The calendar

From 010.

Clarifications, session 2026-09-26:

- Q: Which calendar libraries does `<c-calendar>` support? → A: Cally only. Of daisyUI's three, it is the one library whose markup is written in the template. React Day Picker is a React component, and Vanilla Calendar Pro is an empty `<div class="vc">` that its script fills in, so a component would add nothing to it.
- Q: How does a project see or use the calendar when the package ships no script? → A: The project loads Cally. Without it the browser treats Cally's elements as unknown and shows nothing usable. The documentation says so and shows how to load it. The demo loads Cally so the gallery entry works. The package never does.

### The calendar supports Cally only

daisyUI styles three calendar libraries:

- **Cally** is a set of web components. The calendar is written as markup (`<calendar-date>`, `<calendar-month>`, slotted month icons), so there is real markup for a component to own.
- **React Day Picker** is a React component and cannot be written in a Django template.
- **Vanilla Calendar Pro** is an empty `<div class="vc">` that its script builds. A component would emit one div with one class, which a project can write faster than it can look up the component.

Cally is therefore the only library the component serves. A project using Vanilla Calendar Pro writes its div directly.

The package ships no JavaScript, so the project loads Cally. The demo loads it so the gallery can show a working calendar. That is the demo showing the component in use, not the package depending on Cally, so Article XI's runtime rule still holds.

### D4 — The calendar's paging icons

The spec says `<c-icon>` draws the previous and next icons. `<c-icon>` takes a CSS class string and does no lookup (ADR 0001), and the calendar has to pass it something. `previous_icon` and `next_icon` default to `chevron-left` and `chevron-right`, the names a project's own `<c-icon>` override resolves, as the alert passes its variant name. With the bare `<c-icon>` a caller passes its icon classes, and the gallery example passes Bootstrap Icons classes, which the demo already loads. `icon` is the name the button, alert and menu already use for an icon's classes, so the two attributes follow it.

**ADR:** none — follows ADR 0001 and the alert's precedent.

## The OTP

From 010.

Clarification, session 2026-09-26:

- Q: How many boxes does the OTP show, and what does it accept? → A: `length` boxes, 6 by default, the length most authenticator apps use. daisyUI supports four to six. The input gets the matching `maxlength` and digit `pattern`, plus `inputmode="numeric"` and `autocomplete="one-time-code"`, so phones offer the number keypad and fill the code from a text message.

### The OTP defaults to six digits

daisyUI supports four to six boxes. Six is the length TOTP authenticator apps and most text-message codes use, so it is the default. The `pattern` accepts digits only, matching daisyUI's syntax and the numeric keypad `inputmode` brings up. A project with letter codes overrides `pattern` and `inputmode` on the input, or overrides the component.

### The OTP names itself with visually hidden text

daisyUI puts the OTP inside a `<label>`, whose text would normally name the input. Here the label holds only empty boxes, so the input has no name. Nesting a visible label inside it is invalid HTML, so `label` renders as visually hidden text inside the existing label, with "Verification code" as the default. A visible heading comes from the fieldset legend, and `label` can repeat it for the input.

## The rating

From 010.

Clarifications, session 2026-09-26:

- Q: How does the rating take a colour, when daisyUI has no rating colour modifier? → A: Through `variant`, which gives each item daisyUI's background for that colour role (`variant="warning"` gives `bg-warning`). daisyUI colours rating items with background classes, and Article XIII says to reuse an existing name for the same idea where daisyUI has none. The idea is colour, and its name here is `variant`. It also keeps rating colours on the semantic palette (Article XII), where daisyUI's own examples use literal Tailwind colours.
- Q: What is the rating's item shape called? → A: `shape`, the name `<c-mask>` uses for the same mask classes. It takes `star`, `star-2` and `heart`, and defaults to `star`.
- Q: How is a read-only rating announced? → A: As an image named by its value, "3 out of 5" (translatable), because a row of shapes means nothing to a screen reader on its own. It keeps the per-item markup daisyUI documents, with `aria-current="true"` on the selected item.

### The rating takes colour through `variant`

daisyUI has no rating colour modifier. Its examples colour each item with a background class, usually a literal Tailwind colour such as `bg-orange-400`, which Article XII forbids. Article XIII says that where daisyUI has no name, the attribute reuses the name the package already gives the same idea. Colour is `variant` everywhere else, so `variant="warning"` gives each item `bg-warning`. That keeps the rating on the theme's palette.

### The rating's shape is `shape`

The rating's items are daisyUI masks. FS-004's `<c-mask>` names the mask class `shape`, so the rating does too. The rating offers the three shapes daisyUI's rating examples use (`star`, `star-2`, `heart`). The items are radio inputs, which `<c-mask>` does not emit, so the rating writes the mask classes itself, as daisyUI's rating markup does.

### The read-only rating is announced as an image

daisyUI's read-only markup is a row of `<div>` elements with `aria-current="true"` on the selected one. A screen reader reading that row hears a list of unlabelled shapes, or "1 star, 2 star, 3 star" with no sign of which is current. Naming the whole rating as an image, "3 out of 5", gives the value in one phrase. The per-item markup stays because daisyUI's CSS uses `aria-current` to shade the items.

### Clearing a rating submits an empty value

`clearable` follows daisyUI: a first radio carrying `rating-hidden`, which is invisible and lets the user unset the rating. It carries an empty value, so a cleared rating submits the field with nothing in it, the same thing a blank text input submits. It is checked when no value is given, so an untouched rating submits an empty value instead of leaving the field out of the form.

## The gallery

From 009.

### D2 — The labelled, disabled and invalid examples live in the fieldset's entry

The gallery previews each component once with declared defaults, so a bare control has no name and no disabled or invalid state. Every control is therefore also shown in one composition inside the fieldset's own `@slot` example, in nested fieldsets, which is where an application writes its controls. A nested fieldset can carry the `id` that the description and error ids derive from, which the preview's own fieldset cannot. Each story adds its controls to the composition. The bare previews stay unnamed by construction, as FS-006 D5 (from 008) recorded for the progress bar.

**ADR:** none — follows the gallery approach FS-005 and FS-006 set.

### D6 — The described field gets its own fieldset in the gallery composition

As built, the composition's `account-email` fieldset held every control, so the email's description and error rendered below all of them. That fieldset now holds only the email field it describes, and the other examples follow it inside the outer fieldset. The outer preview's description sample changed so it no longer repeats the inner one. It was an annotation-only edit, made directly when the story was accepted rather than built again.

**ADR:** none — a gallery example.

### D7 — `<c-file_input>` inside gallery-scanned markup

The gallery's catalog registers a component under its file stem — `file_input`, not `file-input` — and its unknown-component lint check compares a source tag against that literal set with no hyphen/underscore normalization, so `<c-form.file-input>` inside the fieldset's `@slot` composition read as a reference to a component that does not exist (3 errors, `cotton_lint --warnings-as-errors`), even though Cotton itself resolves the hyphen form to `file_input.html` at render time and `tests/test_file_input.py`/`tests/test_form_controls.py` use `<c-form.file-input>` freely. This is the same rule FS-006 D6 (from 008) recorded for `<c-radial_progress>` and FS-005 D10/D11 (from 007) recorded for `<c-hover_gallery>`/`<c-hover_3d>`/`<c-text_rotate>`. The fieldset's composition is written `<c-file_input>` for this reason; the README and CHANGELOG still name it `file-input`, the display form the gallery and daisyUI's own naming use. `<c-form.range>` has no hyphen in its tag, so it needed no such rewrite.

**ADR:** none — a lint tool's known-tags limitation, not a design choice; recorded so a future template composing with `file-input` in scanned markup does not rediscover it.

## How the stories were prioritised

From 009.

### Priorities

Priorities reflect how many adopters need each component, and what must ship together. The text input, the label and the fieldset replace `form.field` and are needed in nearly every form, so they are P1 along with the removal itself. The textarea, select, checkbox, radio and toggle appear in most forms beyond the simplest (P2). The file input and range appear in fewer (P3).

From 010.

### Priorities

Priorities reflect how many adopters need each component. The filter appears on list and search pages across most data applications (P1). The calendar and OTP are each needed by many applications, but on few pages, and the calendar also needs a third-party script (P2). The rating belongs to reviews and feedback, which fewer applications have (P3).

## Building and review

From 009.

### D1 — The spec still holds after the eight specifications before it

Eight features were delivered after this spec landed. Read against their specs: FS-009 annotated `form.field`, which this feature removes, as its assumptions expected. FS-003 gave the navbar the `start` and `end` slots whose names this spec reuses, and FS-005 used the same names for the timeline. FS-004's join already describes an input joined with a button. FS-002 kept theme-controller as a class added to a checkbox, radio or toggle, which these controls take through `class`. FS-002, FS-005 and FS-006 use `label` as an accessible-name attribute on components that name themselves. The controls here take no such attribute, because the spec names them through `<c-form.label>`, `aria-label` or `aria-labelledby`. None of them changes a behaviour this spec describes.

**ADR:** none — a check made once for this feature.

### D5 — Design review applied

The review approved the plan with three medium and three low findings, all applied as plan and task edits. The errors' wrapper carries `grid`, because daisyUI's description line is `inline-flex` and only the fieldset's direct children stack. `type` and the toggle's `role` are written by the template and documented as not for the caller, since a second one would be a duplicate attribute. SC-004 is shown by mapping each removed `form.field` test to the CHANGELOG example that rebuilds it. The ADR edit only removes `form.field` from the list. The removal test asserts `TemplateDoesNotExist` naming `form/field`. The no-script, no-invalid-state-of-its-own and page-context rules are each one parametrised test in `tests/test_form_controls.py` rather than a copy per component. The review's notes also brought in the CHANGELOG's form-rendering sentence, the roadmap's fieldset line and a sentence on whitespace-only slots.

**ADR:** none — local to this feature's templates, tests and documentation.

### D10 — Code review applied

The review approved with four medium and three low findings. Six were fixed directly, as test additions and wording, with no further build pass:

- The wrapped input and select each gained a test that the modifiers land on the wrapper and not the control.
- The select gained a start-and-end order test.
- The fieldset's escaping test now covers a list of errors and the description as well as a string.
- The toggle's colour is now asserted.
- The fieldset's composition description reads as current state.
- The fieldset's named slots are documented as taking inline markup only, because each is placed inside one line.

The review's note on width went into the CHANGELOG: `form.field` made every control full width, and the new components do not. The seventh finding asked to reword two commit messages. It was declined: the pull request is squash-merged, so those messages do not reach main, and rewriting pushed history would cost a force-push for no lasting change.

**ADR:** none — tests and documentation local to this feature.

From 010.

### D5 — Design review applied

The review approved the plan with no critical or high findings, four medium and six low. All were applied as plan, research and task edits:

- The rating binds each item's value explicitly inside `blocktrans`, and whole values reach the plural count as numbers, because Django's `blocktrans count` rejects a string. The rating test asserts that every radio's name differs rather than that one exists.
- The calendar's description says the paging icons need icon classes or a resolving `<c-icon>`, and the calendar's bare gallery preview is recorded as having empty paging buttons.
- Cally is pinned to 0.9.2 in the demo and the README, and research R3 is checked against that version's source: its paging button has no name of its own, so the slotted text names it.
- The filter's reset name is a `hidden` span, which drops the ordering rule and its test. The filter's bare preview is empty, since daisyUI hides the reset until an option is chosen, so its colours and sizes are shown in the composition.
- The filter and rating descriptions say that `autofocus` on the group does nothing and that `required` cannot stop an empty submission once there is a reset or a clearable item. D2's choice to leave `autofocus` on the wrapper stands.
- The OTP pattern's braces use `templatetag`, the read-only rating's name defaults the value to 0, and the browser check submits the filter, OTP and rating in one form.

One finding asks that the spec's tag names match what ships. The `form.` names (D1) are raised with the maintainer when the built feature is shown, where a rename is still cheap either way.

**ADR:** none — plan and documentation edits local to this feature.

### D6 — The roadmap records every delivered group

With the specialised inputs in, R7 is delivered. Updating the roadmap's status found R1 to R6 delivered as well, by the features before this one, with their status lines never updated. All seven now read as delivered, each brief rewritten to say what is true now, in the same change that completes the last of them. The cleanup pass renamed `rating_items`' first parameter from `max`, which shadowed a builtin behind a lint suppression, to `highest`.

**ADR:** none — roadmap housekeeping and a parameter name.

### D7 — Code review applied

The review approved with two medium and four low findings, all fixed in one pass:

- `filter_options` treats a string as empty, so `options="a,b"` written without the colon renders no options instead of one button per character. The prop description says to use `:options` and that grouped choices are not supported.
- A test resolves each default accessible name through gettext (the filter reset, the calendar's paging names, the OTP, the rating's "No rating" and its read-only name), as the alert and loading tests do. Hard-coding any of them now fails.
- A new `checked_value` filter gives the value of the rating item that is actually checked. The read-only name reads from it, so a value that checks nothing reads as zero, matching what is drawn. A clearable rating's hidden item is checked when no item is, not when `value` is falsy, so `value="9"` or `value="0"` leaves the rating cleared.
- The three copies of the composition's unique-id test are one test.

**ADR:** none — fixes and tests local to this feature.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### Names and the removed field

- **010's text names `<c-filter>`, `<c-calendar>`, `<c-otp>` and `<c-rating>`** (its clarifications, research and the decisions before D1). The components are `<c-form.filter>`, `<c-form.calendar>`, `<c-form.otp>` and `<c-form.rating>`, with their templates in `daisy_cotton/templates/cotton/form/`, as 010's D1 records (CHANGELOG v0.1.0, Added).
- **`form.field` no longer exists.** 009's decisions describe it in the present tense ("`form.field` renders daisyUI's fieldset, a label and one of seven controls", "Attributes that do not carry over"): that is the component as it stood before it was removed. `<c-form.field>` now raises `TemplateDoesNotExist` naming `form/field` (`tests/test_form_field_removed.py::TestFormFieldRemoved::test_rendering_raises_template_does_not_exist`), and the CHANGELOG's v0.1.0 *Removed* entry gives the fieldset, label and control that replace each case. The flat name `<c-input>` resolves to nothing either (`::TestOldFlatInputNameRemoved`).

### The gallery

- **The file input in the fieldset's composition is written `<c-form.file_input>`**, not `<c-file_input>` (009's D7). D7 was written before the components moved under `form.` (009's D11); the composition now writes `<c-form.file_input>` (`daisy_cotton/templates/cotton/form/fieldset.html`, the default `@slot` example), for the same reason: the gallery's linter compares a tag against the file stems as they are (`django_cotton_gallery/core/linter/__init__.py`, `known_tags`). That limitation is open as https://github.com/django-mvp/daisy-cotton/issues/107, whose list of affected tags names the hover gallery, the hover 3D and the text rotate but not the file input.
- **The gallery and Cotton versions have moved on** (research, "Where the evidence comes from"). The lockfile resolves django-cotton 2.10.0 and django-cotton-gallery 1.1.0, and the package requires django-cotton 2.9 or later (`pyproject.toml`; CHANGELOG v0.3.0). 009's R5 and 010's R5 still hold in 1.1.0: a preview built from declared defaults is one tag of the component with only those defaults (`django_cotton_gallery/core/preview/tag_builder.py`, `build_default_tag`).

### The fieldset

- **The fieldset's description does not mention wrapping long lines** (009's R3: "the fieldset's description says a project adds `whitespace-normal` through the named slot when it needs long lines to wrap"). The `@description` of `daisy_cotton/templates/cotton/form/fieldset.html` (line 1) says nothing about it, and neither does the README or the CHANGELOG. daisyUI's `.label` is still `white-space:nowrap`, so a long description or error line does not wrap.

### The filter

- **The reset's name is a `hidden` `<span>`, not visually hidden text** (010's clarification on the reset: "a visually hidden "Clear filter""). As 010's D5 records, it is `<span hidden id="…">` before the reset (`daisy_cotton/templates/cotton/form/filter.html`), which `aria-labelledby` still reads (`tests/test_filter.py::TestFilterReset::test_the_labelledby_target_is_hidden_and_unique`).

### The OTP

- **Every attribute but `class` lands on the input** (010's clarification on which attributes reach the input, and US3-5: "any other attribute lands on the label"). As 010's D2 settled, `{{ attrs }}` is written on the `<input>` and only `class` reaches the `<label>` (`daisy_cotton/templates/cotton/form/otp.html`; `tests/test_otp.py::TestOtpAttributeRouting::test_value_autofocus_form_and_an_extra_attribute_reach_the_input`).
- **`pattern` and `inputmode` are declared attributes** (010's "The OTP defaults to six digits": "A project with letter codes overrides `pattern` and `inputmode` on the input, or overrides the component"). The template declares both, so a caller's value replaces the default and each is written once (`otp.html`; `tests/test_otp.py::TestOtpPatternAndInputmode`).

### The calendar

- **More than one month writes `months` on the root** (010's FR-015 names only the `<calendar-month>` elements). `daisy_cotton/templates/cotton/form/calendar.html` writes `months="<n>"` on `<calendar-date>` or `<calendar-range>` when there is more than one month, which makes Cally page by that many, as 010's R3 describes (`tests/test_calendar.py::TestCalendarMonths::test_more_than_one_month_is_written_on_the_root`; CHANGELOG v0.1.0).
- **The alert no longer passes its variant name to `<c-icon>`** (010's D4: "as the alert passes its variant name"). Since CHANGELOG v0.2.0 (*Changed*), the alert draws an icon only when `icon` is given (`daisy_cotton/templates/cotton/alert.html`, line 20). The calendar's own defaults, `chevron-left` and `chevron-right`, are unchanged.
- **ADR 0001's list of components that call `<c-icon>` does not name the calendar** (009's D4 records only that `form.field` left that list). `docs/adr/0001-icon-is-an-extension-point.md`, line 20, names `button`, `alert`, `card` and `dock.item`; `calendar.html` calls `<c-icon>` for both paging buttons.

### The template tags

- **The menu does not call `unique_id`** (010's R4: "already generates ids (`dropdown`, `menu`, `table`)"). The templates that call it are `dropdown/index.html`, `table.html`, `form/filter.html` and `form/rating.html`.

### Browser checks

- **No test in the suite runs a browser** (009's R8, 010's R8). Each pull request records one check in a browser against the running gallery, with an axe-core scan, which was never added to the suite. For the core controls (https://github.com/django-mvp/daisy-cotton/pull/112, in Chromium) it found that every control in the fieldset's example has a name, the radio group is announced by its legend and the arrow keys move within it, the email field exposes its help text and error as its description, toggles are switches and Space toggles a checkbox and a toggle, Tab skips disabled controls, and wrapped controls show the focus ring. For the specialised inputs (https://github.com/django-mvp/daisy-cotton/pull/113) it found that the filter hides and restores its options by pointer and keyboard, typing six digits fills the code field's boxes, the arrow keys change a rating and the focused star scales up, Cally loads with its paging buttons named "Previous" and "Next" and a two-month range showing consecutive months, and one form submits a filter, a code and a rating. Neither run checked `aria-invalid` being announced, pasting a code, the number keypad and autofill, the filter's empty value after the reset, clearing a rating, or paging, choosing a date and paging by two in the calendar from the keyboard. The suite asserts only what rendered markup shows. `.github/workflows/tests.yml` has no browser step.
