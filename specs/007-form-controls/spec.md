# FS-007: Form controls

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer gets daisyUI's data-input components as Cotton components under the `form.` namespace: the text input, textarea, select, checkbox, radio, toggle, range and file input, the label and fieldset that name and group them, and four specialised inputs: the filter, the one-time code (OTP) field and the rating, built from the same native elements, and the calendar. Each emits the markup and classes daisyUI documents, takes daisyUI's own names for its modifiers, and takes plain values (a name, a value, a list of options, a list of error messages), so wiring it to a Django form is the host project's job. There is no single component for a whole field: a field is a fieldset, a label and a control written together, and the fieldset carries the field's help text and errors with ids a control can point at. None of them ships a script. The calendar is the one that needs one: it writes the markup daisyUI styles for the Cally library, which the host project loads. The person using the page gets native controls that the keyboard reaches and a screen reader names, a toggle announced as a switch, radio groups named by their legend, a filter and a rating that submit like any radio group and can be cleared, a code field that works with the number keypad and autofill, and a read-only rating announced as one score. daisyUI's validator gets no component: it is a class added to another control.

## User stories

### US-1 — A developer builds a text input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.input name="q" placeholder="Search">`, **When** it renders, **Then** it is a single `<input type="text">` carrying `input` and those attributes.
2. **Given** `<c-form.input type="email" variant="primary" size="lg" ghost>`, **When** it renders, **Then** it is an `<input type="email">` carrying `input`, `input-primary`, `input-lg` and `input-ghost`.
3. **Given** a `start` slot holding `<span class="label">https://</span>` and an `end` slot holding a `<kbd>`, **When** it renders, **Then** a `<label>` carries `input` and the modifier classes and holds the start content, the `<input>` and the end content in that order, and the inner `<input>` carries no class. Either slot alone also gives this wrapped form.
4. **Given** a wrapped input with `class="w-full" name="site" required id="site" aria-describedby="site-errors"`, **When** it renders, **Then** `w-full` is on the wrapper, and `name`, `required`, `id` and `aria-describedby` are on the `<input>`.
5. **Given** `<c-form.input class="join-item">` with no slots, **When** it renders, **Then** it is a single element that composes inside a join.
6. **Given** `<c-form.input variant="error" aria-invalid="true">`, **When** it renders, **Then** it carries `input-error` and `aria-invalid="true"`.
7. **Given** bare `required` and `disabled`, **When** it renders, **Then** both reach the `<input>` as bare attributes.

### US-2 — A developer names a control with a label above it, around it, or floating over it — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.label for="id_email" text="Email">`, **When** it renders, **Then** it is a `<label class="label" for="id_email">` reading "Email".
2. **Given** `<c-form.label text="Remember me">` wrapping a `<c-form.checkbox>`, **When** it renders, **Then** the `<label>` holds the checkbox and then the text.
3. **Given** `<c-form.label text="Email" floating>` wrapping a `<c-form.input placeholder="Email">`, **When** it renders, **Then** it is daisyUI's floating label: a `<label>` carrying `floating-label` and not `label`, holding the input and then a `<span>` with the text.
4. **Given** `class` and another attribute on the label, **When** it renders, **Then** the class joins the label's own and the attribute lands on the `<label>`.

### US-3 — A developer groups controls in a fieldset with a legend, help text and errors — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.fieldset legend="Shipping">`, **When** it renders, **Then** it is a `<fieldset class="fieldset">` whose first child is a `<legend class="fieldset-legend">` reading "Shipping", followed by the default slot.
2. **Given** `<c-form.fieldset id="f-email" description="We never share it.">`, **When** it renders, **Then** the description is a `<p class="label">` after the slot content, carrying the id `f-email-description`, and the fieldset carries `id="f-email"` once.
3. **Given** `errors` as a string, a list of strings or a Django `ErrorList`, **When** the fieldset renders, **Then** each message is a `<p class="label text-error">` inside one `<div class="grid">` after the description, and with an `id` that `<div>` carries `<id>-errors`.
4. **Given** a fieldset with no `legend`, `description` or `errors`, or with an empty string or an empty list as `errors`, **When** it renders, **Then** it emits no empty legend, description or errors element, and with no `id` it emits neither derived id.
5. **Given** `legend`, `description` and `errors` filled as named slots, **When** the fieldset renders, **Then** each renders in its place, in the order legend, default slot, description, errors.
6. **Given** a description or an error message containing HTML, **When** the fieldset renders, **Then** the markup is escaped.
7. **Given** a fieldset with an `id`, a description and errors, holding a `<c-form.label for>` and a `<c-form.input>` whose `aria-describedby` names `<id>-description` and `<id>-errors`, **When** it renders, **Then** the input is a whole field: labelled, described by the help text and by the errors.
8. **Given** any of the eight controls with neither `variant="error"` nor `aria-invalid`, **When** it renders, **Then** it carries no `aria-invalid` and no error class: only the developer marks a control invalid.
9. **Given** three `<c-form.radio>` sharing a name, each in its own `<c-form.label>`, inside `<c-form.fieldset legend="Shipping method">`, **When** it renders, **Then** the radios sit under the legend, each inside its own label.
10. **Given** the fieldset's gallery entry, **When** a developer opens it, **Then** its example is a form section showing every control labelled, invalid and disabled: an invalid, required email field in its own fieldset naming both derived ids in `aria-describedby`, a floating label, start and end content, a labelled radio group in a nested fieldset, and a nested fieldset each for the filters, the calendars, the code fields and the ratings, with no id used twice.

### US-4 — A screen-reader user hears each control's name and the help text and errors linked to it — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a control whose `id` a `<c-form.label for>` names, **When** a screen reader reaches it, **Then** it is announced by the label's text.
2. **Given** a control inside a wrapping label or a floating label, **When** a screen reader reaches it, **Then** it is announced by the label's text.
3. **Given** a control whose `aria-describedby` names the fieldset's derived ids, **When** a screen reader reaches it, **Then** the help text and the error messages are announced as its description.
4. **Given** a control the developer gave `aria-invalid="true"`, **When** a screen reader reaches it, **Then** it is announced as invalid.

### US-5 — A developer builds a textarea — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.textarea name="bio" rows="3" variant="secondary" size="sm">Hello</c-form.textarea>`, **When** it renders, **Then** it is a single `<textarea>` carrying `textarea`, `textarea-secondary` and `textarea-sm`, with `name` and `rows`, and "Hello" as its value exactly as written.
2. **Given** `ghost`, **When** it renders, **Then** it carries `textarea-ghost`.
3. **Given** `variant="error" aria-invalid="true"`, **When** it renders, **Then** it carries `textarea-error` and `aria-invalid="true"`.

### US-6 — A developer builds a select — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.select name="plan" ghost>` with `<option>` elements in the default slot, **When** it renders, **Then** it is a single `<select>` carrying `select` and `select-ghost` and holding the options.
2. **Given** a select with a `start` or an `end` slot, **When** it renders, **Then** a `<label>` carries `select` and the modifier classes and holds the start content, the `<select>` and the end content in that order; `class` is on the wrapper, and `name` and the other attributes are on the `<select>`, which carries no class.
3. **Given** `variant="error" aria-invalid="true"`, **When** it renders, **Then** it carries `select-error` and `aria-invalid="true"`.

### US-7 — A developer builds a checkbox — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.checkbox name="remember" variant="primary" size="sm" checked>`, **When** it renders, **Then** it is a checked `<input type="checkbox">` carrying `checkbox`, `checkbox-primary` and `checkbox-sm`.
2. **Given** `disabled`, **When** it renders, **Then** the input carries the native `disabled` attribute.
3. **Given** `class`, **When** it renders, **Then** it joins the checkbox's own classes.

### US-8 — A developer builds a group of radio buttons — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.radio name="ship" value="std" variant="accent">`, **When** it renders, **Then** it is an `<input type="radio">` carrying `radio` and `radio-accent`, with that name and value.
2. **Given** `disabled`, **When** it renders, **Then** the input carries the native `disabled` attribute.
3. **Given** `class`, **When** it renders, **Then** it joins the radio's own classes.

### US-9 — A keyboard user moves through a radio group with the arrow keys and hears the group's legend — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** three radio buttons sharing a name inside `<c-form.fieldset legend="Shipping">`, each in a `<c-form.label>`, **When** a keyboard user tabs into the group, **Then** the group is announced as "Shipping", the arrow keys move between the options, and each option is announced by its label.

### US-10 — A developer builds a toggle — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.toggle name="notify" size="lg" variant="primary">`, **When** it renders, **Then** it is an `<input type="checkbox" role="switch">` carrying `toggle`, `toggle-lg` and `toggle-primary`.
2. **Given** `disabled`, **When** it renders, **Then** the input carries the native `disabled` attribute.
3. **Given** `class`, **When** it renders, **Then** it joins the toggle's own classes.

### US-11 — A screen-reader user hears a toggle as a switch that is on or off — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a labelled toggle, **When** a screen reader reaches it, **Then** it is announced as a switch with its label and its on or off state.

### US-12 — A developer builds a file input — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.file-input name="avatar" accept="image/*" variant="info" ghost>`, **When** it renders, **Then** it is an `<input type="file">` carrying `file-input`, `file-input-info` and `file-input-ghost`, with `name` and `accept`.
2. **Given** `disabled`, **When** it renders, **Then** the input carries the native `disabled` attribute.

### US-13 — A developer builds a range slider — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.range name="volume" value="40" variant="success" size="xs">`, **When** it renders, **Then** it is an `<input type="range">` carrying `range`, `range-success` and `range-xs`, with `min="0"` and `max="100"`.
2. **Given** `<c-form.range min="10" max="20" step="2">`, **When** it renders, **Then** those values replace the defaults, each written once; a `min` of 0 given as a number still renders.
3. **Given** `vertical`, **When** it renders, **Then** it carries `range-vertical`.

### US-14 — A developer builds a filter — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.filter name="status" :options="['Open', 'Closed']">`, **When** it renders, **Then** it is a `<div>` carrying `filter` with `role="radiogroup"` and no `<form>`, holding first a reset radio carrying `btn` and `filter-reset` with an empty value, then one radio carrying `btn` per option, all named `status`, each showing its option through `aria-label`.
2. **Given** options as (value, label) pairs, such as a form field's choices, **When** it renders, **Then** each radio carries the value and shows the label.
3. **Given** `value="Closed"`, **When** it renders, **Then** that option is checked and no other; a `value` matching no option checks nothing, so every option shows.
4. **Given** two filters on one page with no `name`, **When** they render, **Then** each gets its own generated name, shared by its own radios only.
5. **Given** `variant="primary"` and `size="sm"`, **When** it renders, **Then** every option and the reset carry `btn-primary` and `btn-sm`.
6. **Given** `label="Status"`, **When** it renders, **Then** the wrapper carries `aria-label="Status"` and no radio does.
7. **Given** `required`, `disabled` and `form`, **When** it renders, **Then** each lands on every radio and not on the wrapper; `id`, `class` and any other attribute land on the wrapper.
8. **Given** an empty options list, no options, or options given as a plain string, **When** it renders, **Then** only the reset renders.
9. **Given** the fieldset's gallery entry, **When** a developer opens it, **Then** a fieldset with a legend holds a row of filters: one with nothing chosen, one with (value, label) options and one chosen, and a coloured and sized pair, each with its own name and an accessible name.

### US-15 — A keyboard user chooses and clears a filter, and the form sends the choice — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered filter, **When** a keyboard user tabs to it and uses the arrow keys, **Then** they move between the options and the reset, each with a visible focus indicator, and choosing an option hides the others and shows the reset.
2. **Given** a filter inside a form with the option "Closed" chosen, **When** the form submits, **Then** it sends `status=Closed`; after the reset is chosen it sends `status` with an empty value.

### US-16 — A screen-reader user hears a filter's group and its reset by name — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a filter with a `label`, or inside a fieldset whose legend names it, **When** a screen reader reaches it, **Then** it is announced as a radio group with that name, and each option by its label.
2. **Given** the reset, **When** a screen reader reaches it, **Then** it is announced as the translatable "Clear filter", or as `reset_label` when given, while it shows "×".

### US-17 — A developer builds a calendar drawn by Cally — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.calendar>`, **When** it renders, **Then** it is a single Cally `<calendar-date>` element carrying `cally`, holding the previous and next paging content in Cally's `previous` and `next` slots and then one `<calendar-month>`.
2. **Given** `range`, **When** it renders, **Then** the root is `<calendar-range>` instead, with the same class and slots, and `range` is not written as an attribute.
3. **Given** `months="2"`, **When** it renders, **Then** it holds two `<calendar-month>` elements, the second carrying `offset="1"`, and the root carries `months="2"`; `months="3"` adds a third with `offset="2"`, and a value that is not a positive whole number gives one month and no `months` attribute.
4. **Given** `value`, `min`, `max`, `locale`, `first-day-of-week`, `id` or any other attribute, **When** it renders, **Then** it lands on the root element unchanged, where Cally reads it.
5. **Given** `previous_icon` and `next_icon`, **When** it renders, **Then** `<c-icon>` draws each, hidden from assistive technology; without them the icons are `chevron-left` and `chevron-right`.
6. **Given** `class`, **When** it renders, **Then** it joins `cally` on the root, once, and reaches neither icon nor any month.
7. **Given** the fieldset's gallery entry, **When** a developer opens it, **Then** a fieldset with a legend holds a single-date calendar with a chosen date, a minimum and a maximum, and a two-month range calendar, both drawing their paging icons from the demo's icon font.

### US-18 — A keyboard user pages through a calendar and picks a date — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a page that loads Cally, **When** a keyboard user tabs into the calendar, **Then** they can change month, move between days and choose one, with a visible focus indicator throughout.
2. **Given** a two-month calendar, **When** the user pages forward, **Then** it moves by two months.

### US-19 — A screen-reader user hears the calendar's paging buttons as Previous and Next — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a calendar on a page that loads Cally, **When** a screen reader reaches its paging buttons, **Then** they are announced as the translatable "Previous" and "Next", whatever icon they show.

### US-20 — A developer builds a one-time code field — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.otp name="code">`, **When** it renders, **Then** it is a `<label>` carrying `otp`, holding six empty `<span>` boxes, then an `<input type="text" name="code">` with `maxlength="6"`, `pattern="[0-9]{6}"`, `inputmode="numeric"` and `autocomplete="one-time-code"`, then a visually hidden `<small>` naming it.
2. **Given** `length="4"`, **When** it renders, **Then** there are four boxes, and `maxlength` and `pattern` allow four digits; a `length` that is not a positive whole number gives six.
3. **Given** `variant="error"`, `size="lg"` and `joined`, **When** it renders, **Then** the label carries `otp-error`, `otp-lg` and `otp-joined`.
4. **Given** `id`, `name`, `value`, `required`, `disabled`, `autofocus`, `form` or any other attribute, **When** it renders, **Then** it lands on the input; `class` lands on the label, and `input_class` on the input.
5. **Given** `pattern` and `inputmode`, **When** it renders, **Then** they replace the defaults, each written once.
6. **Given** the fieldset's gallery entry, **When** a developer opens it, **Then** a fieldset with a legend holds a labelled six-digit field, a joined four-digit field and a disabled field, each with its own name and an accessible name.

### US-21 — A user types, pastes or autofills a one-time code — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered code field on a phone, **When** the user focuses it, **Then** the number keypad opens and a code from a text message is offered.
2. **Given** a rendered code field, **When** a user types or pastes a six-digit code, **Then** each digit shows in its own box, the field shows a visible focus indicator, and the form submits the code under the input's name.

### US-22 — A screen-reader user hears what a one-time code field asks for — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a code field with no `label`, **When** a screen reader reaches the input, **Then** it is announced as the translatable "Verification code"; **Given** `label="Code from your authenticator app"`, **Then** it is announced as that.

### US-23 — A developer builds a rating — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-form.rating name="score" label="Your rating">`, **When** it renders, **Then** it is a `<div>` carrying `rating` with `role="radiogroup"` and `aria-label="Your rating"`, holding nothing but five radios named `score` with the values 1 to 5, each carrying `mask` and `mask-star`, and none checked.
2. **Given** `max="10"` and `value="7"`, **When** it renders, **Then** there are ten radios and the seventh is checked; a `value` above `max`, below the lowest step, off the step or not a number checks nothing, and a `max` that is not a positive whole number gives five.
3. **Given** `clearable`, **When** it renders, **Then** a first radio carrying `rating-hidden`, with an empty value and the translatable name "No rating", comes before the items, and it is checked whenever no item is.
4. **Given** `half`, **When** it renders, **Then** the wrapper carries `rating-half`, each whole value becomes two radios carrying `mask-half-1` and `mask-half-2`, the values run from 0.5 to `max` in steps of 0.5, and a half `value` checks its half radio.
5. **Given** `shape="heart"`, `variant="warning"` and `size="lg"`, **When** it renders, **Then** every item carries `mask-heart` and `bg-warning`, and the wrapper carries `rating-lg`; `star`, `star-2` and `heart` give their mask classes, and the default is `star`.
6. **Given** `readonly value="3"`, **When** it renders, **Then** the items are `<div>` elements, not inputs, the third carries `aria-current="true"`, the wrapper has `role="img"` named "3 out of 5" and no radio group, and no form attribute and no clearing radio is written; a value that checks nothing reads as "0 out of 5" and marks no item.
7. **Given** two ratings with no `name`, **When** they render, **Then** each gets its own generated name; `required`, `disabled` and `form` land on every radio, once each, and `id`, `class` and any other attribute on the wrapper.
8. **Given** the fieldset's gallery entry, **When** a developer opens it, **Then** a fieldset with a legend holds a clearable rating, a half-star rating with a value, a disabled rating with a value and a read-only rating with a value, each interactive one with its own name and every one with an accessible name.

### US-24 — A keyboard user sets a rating with the arrow keys — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered interactive rating, **When** a keyboard user tabs to it and uses the arrow keys, **Then** the value changes and the focused item shows a visible focus indicator, even through daisyUI's mask.
2. **Given** a clearable rating inside a form, **When** the user clears it and the form submits, **Then** the field is sent with an empty value.

### US-25 — A screen-reader user hears each rating value and a read-only score — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** an interactive rating, **When** a screen reader reaches it, **Then** it is announced as a radio group with its `label`, and each radio by its value, from "1 star" to "5 stars", translated and pluralised; a half value reads as, for example, "1.5 stars".
2. **Given** `readonly value="3"`, **When** a screen reader reaches it, **Then** it is announced as one image, "3 out of 5", translated, and not as a row of shapes.

## Behaviour

### Conventions

- All fourteen follow the conventions in FS-001: the attribute vocabulary, `class` merged into the component's own class list, colour from the semantic palette, translatable text, no script of their own, `<c-icon>` for any icon, and every declared name given a default so a page variable of the same name changes nothing (`tests/test_form_controls.py`, `tests/test_specialised_inputs.py`).
- Particular here: `variant` takes daisyUI's eight colours on every control, the filter, the OTP and the rating; `size` takes `xs` to `xl` and is daisyUI's scale, never the native `size` attribute of an input (its width in characters) or a select (its visible rows), so `size="4"` emits no class and never reaches the element. The fieldset and label take neither, since daisyUI gives them no colour or size.
- `class` goes to the element that carries daisyUI's class; every other attribute goes to the native control, where it has an effect. On a wrapped input or select that means `class` on the `<label>` wrapper and the rest on the `<input>` or `<select>`; on the OTP, `class` on its `<label>` and the rest on its input. The filter and the rating are groups of radios: `name`, `required`, `disabled` and `form` are declared and written on every radio, and everything else, `id` included, goes to the wrapper, where a fieldset's `aria-describedby` also belongs. `autofocus` on a group does nothing.
- `type`, and the toggle's `role`, are written by the template and not accepted; a caller's second one would be a duplicate attribute the browser resolves to the first.
- Components take plain values. A form field's choices can be passed as a filter's options and an `ErrorList` as a fieldset's errors, but no component reads a Django form or bound field.

### Building a field

- There is no component for a whole field. A field is a `<c-form.fieldset>`, a `<c-form.label>` and a control written together: the label names the control, the fieldset's description and errors describe it through `aria-describedby`, and a group of controls shares the fieldset's legend. `<c-form.field>` and the flat names such as `<c-input>` resolve to no template (`tests/test_form_field_removed.py`).
- A control is named only by the caller: a `<c-form.label>`, an `aria-label` or an `aria-labelledby`. A legend names the group, not a control inside it, so a fieldset holding one control still gives it its own label. A `for` that matches no `id` names nothing. Every control's description says so.
- A disabled fieldset disables every control inside it; that is the browser's, and the component adds nothing.

### The invalid state

- A control is invalid when the caller says so: `variant="error"` for daisyUI's error colour and `aria-invalid="true"`, which passes through like any attribute. No control sets either on its own, and the fieldset cannot reach into its slot to set them, so errors on a fieldset never mark a control.

### Text input and select

- `<c-form.input>` renders an `<input>` with `type="text"` unless `type` is given. The gallery offers the text-like types; `checkbox`, `radio`, `range` and `file` are not refused but daisyUI does not style them with `input`, and each has its own component. It takes `variant`, `size` and `ghost`.
- `<c-form.select>` renders a `<select>` holding its default slot as the options, with `variant`, `size` and `ghost`.
- Both take `start` and `end` slots for content inside the box: daisyUI's inline label written as `<span class="label">`, an icon or a keyboard hint. Filling either gives daisyUI's wrapped form, a `<label>` carrying the daisyUI classes and `class` and holding start, control, end; the inner control carries no class. A wrapped control's own `<label>` also names it, so its start and end text joins the name a separate `<c-form.label for>` gives.

### Textarea

- `<c-form.textarea>` renders a `<textarea>` whose value is the default slot exactly as written, whitespace included, with `variant`, `size` and `ghost`.

### Checkbox, radio and toggle

- `<c-form.checkbox>`, `<c-form.radio>` and `<c-form.toggle>` each render one native `<input>` carrying `checkbox`, `radio` or `toggle`, with `variant` and `size`. The toggle is a checkbox with `role="switch"`, so assistive technology reports on and off. Native states such as `checked` and `disabled` pass through as bare attributes.
- A radio group is radios sharing a `name`, each in its own `<c-form.label>`, inside a `<c-form.fieldset>` whose legend names the group.
- A checkbox's indeterminate state can only be set from the host project's script.

### File input and range

- `<c-form.file-input>` renders an `<input type="file">` carrying `file-input`, with `variant`, `size` and `ghost`. Its template is `form/file_input.html`; Cotton resolves the hyphenated tag to it.
- `<c-form.range>` renders an `<input type="range">` carrying `range`, with `variant`, `size` and `vertical` (`range-vertical`). It always writes `min` and `max`, once each, defaulting to the browser's 0 and 100, because daisyUI requires both.

### Label

- `<c-form.label>` renders a `<label class="label">` holding its default slot and then `text`; `for` and every other attribute pass through. Above a control it points at the control's `id` with `for`; around a checkbox, radio or toggle the slot holds the control and `text` follows it. Rich label content, such as a badge, goes in the slot.
- `floating` renders daisyUI's floating label instead: a `<label class="floating-label">` holding the slot's control and then a `<span>` with `text`. It floats only while the field has a placeholder or a value, a select never matches `:placeholder-shown` so a label around one always sits floated, and it is only for an unwrapped control, since a wrapped one would put a label inside a label.
- `class="sr-only"` hides the label visually and keeps the name.

### Fieldset

- `<c-form.fieldset>` renders a `<fieldset class="fieldset">` holding, in order, a `<legend class="fieldset-legend">` when `legend` is given, the default slot, the `description` as a `<p class="label">`, and the `errors` as one `<div class="grid">` holding a `<p class="label text-error">` per message. `errors` takes a string or a list; a Django `ErrorList` takes the list branch. Each of the three is also a named slot, placed inside one line, so it takes inline markup only; a named slot holding only whitespace still renders its element. An empty value renders nothing, and messages are escaped.
- With `id`, the fieldset writes it once and the description and errors carry `<id>-description` and `<id>-errors`, so a control names both in `aria-describedby`; without `id`, neither is written.

### Filter

- `<c-form.filter>` uses daisyUI's filter structure without a `<form>`, so it can sit inside a larger form: a `<div class="filter" role="radiogroup">` holding a hidden `<span>` with the reset's name, the reset radio (`btn filter-reset`, empty value), then one `btn` radio per option, all sharing one `name`. daisyUI's CSS hides the unchecked options once one is checked, shows the reset only then, and draws each radio's text from its `aria-label`.
- `options` is a list of values, each its own label, or (value, label) pairs, the shape of a Django `choices` list; it must be given as `:options` so it arrives as a list. Grouped choices are not supported, and a string gives no options. `value` checks the option whose value matches as a string.
- The reset keeps `aria-label="×"`, so it shows the glyph, and takes its name from the hidden `<span>` through `aria-labelledby`, which wins: "Clear filter", translated, or `reset_label`.
- `label` names the group on the wrapper; a fieldset legend names it instead when `label` is left out. `variant` and `size` give `btn-{variant}` and `btn-{size}` on every radio; other button styles come from overriding the component.
- An empty `name` generates one with `unique_id`, which keeps the radios together but means nothing to a form, so a submitted filter needs a `name`. With the reset, `required` cannot stop an empty submission.

### Calendar

- `<c-form.calendar>` writes Cally's `<calendar-date>`, or `<calendar-range>` with `range`, carrying daisyUI's `cally` class. It shows nothing until the host project loads Cally, and the package never loads it. The README's *Calendar* section shows the script tag for a pinned version and the few lines that copy a chosen date from the calendar's `change` event into a hidden form input; for a range the value is the two dates joined with a slash.
- The paging content is a `<span slot="previous">` and a `<span slot="next">`, each holding a `<c-icon>` hidden from assistive technology and a visually hidden "Previous" or "Next", which names Cally's button. `previous_icon` and `next_icon` are passed to `<c-icon>` as its `name`, defaulting to `chevron-left` and `chevron-right`, which only a project's own resolving `<c-icon>` turns into icons; with the bare `<c-icon>`, pass icon classes. Without either the buttons show nothing but are still named.
- `months` sets how many `<calendar-month>` elements show, each after the first offset by one more, and writes the count on the root above one, so paging moves by that many. Cally's own attributes pass through unchanged. Cally's elements handle the keyboard and name their day buttons.

### OTP

- `<c-form.otp>` renders daisyUI's `<label class="otp">` holding `length` empty `<span>` boxes (six by default), one text input, and a visually hidden `<small>` naming it. The name is a `<small>` after the input, not a `<span>`, because daisyUI counts and draws every `<span>` child as a box.
- The input carries `maxlength` equal to `length`, a `pattern` of exactly `length` digits, `inputmode="numeric"` and `autocomplete="one-time-code"`. `pattern` and `inputmode` replace those defaults for letter codes. daisyUI styles four to six boxes; another length renders that many, unstyled. A `value` longer than `length` renders as given, and `maxlength` stops the user adding to it.
- `variant`, `size` and `joined` give `otp-{variant}`, `otp-{size}` and `otp-joined` on the label. `disabled` must be on the input for daisyUI's disabled look, which it is. `input_class` adds classes to the input, such as `validator`.
- `label` replaces the default name "Verification code". A visible heading comes from a fieldset legend.

### Rating

- `<c-form.rating>` renders a `<div class="rating" role="radiogroup">` holding `max` radios (five by default) sharing one `name`, each carrying `mask`, the mask class for `shape` and `bg-{variant}`, since daisyUI colours rating items with a background and has no rating colour modifier. `size` gives `rating-{size}` on the wrapper. Nothing but items sits inside the wrapper, because daisyUI styles every descendant as one, so `label` is the wrapper's `aria-label`.
- `value` checks the matching item, compared as a number. `half` adds `rating-half` and two radios per whole value; `clearable` adds a first `rating-hidden` radio with an empty value, checked whenever no item is, so an untouched or cleared rating submits an empty value. With it, `required` cannot stop an empty submission.
- Each radio is named by its value, "1 star" to "5 stars", through a pluralised translatable string; half values use one translatable string with the number in it, since gettext counts only whole numbers.
- `readonly` renders `<div>` items, marks the checked one with `aria-current="true"` (daisyUI's CSS shades up to it), and names the wrapper as an image, "`value` out of `max`", translated, reading the value of the item actually checked, so an unmatched value reads as zero. It submits nothing and is never clearable.
- An empty `name` generates one with `unique_id`, as the filter does.

### The template tags

- Four tags in `daisy_cotton/templatetags/daisy_cotton.py` do what Django's template language cannot: `count_range` turns a count into `range(n)`, falling back to a default for anything that is not a positive whole number (the OTP's boxes, the calendar's months, the rating's `max`); `filter_options` turns a filter's options into value, label and checked entries, treating a string or a non-iterable as empty; `rating_items` builds the rating's items, whole values as integers for the plural count and half values as strings; and the `checked_value` filter gives the value of the rating item actually checked, or an empty string.

### Documentation and gallery

- Each of the fourteen is annotated for the component gallery (FS-009). A bare preview has only declared defaults, so a control's preview has no accessible name and no disabled or invalid state; each description says what the control needs and points to the fieldset's entry. That entry's example composes every control, labelled, invalid and disabled, in the nested fieldsets an application writes. The demo loads Cally so the calendar's preview works (FS-009). Inside gallery-scanned markup the file input is written `<c-form.file_input>`, because the gallery's linter knows only the underscored spelling (https://github.com/django-mvp/daisy-cotton/issues/107).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **Every data-input component sits under `form.`**, named after its daisyUI component, so a project's form markup reads as one family and names such as `input` and `label` stay free.
- **No component draws a whole field.** A field is a fieldset, a label and a control, each one daisyUI component; the fieldset carries the help text and errors.
- **Labels come from `<c-form.label>`** in daisyUI's three `<label>` shapes; the inline label inside an input's box is `start` or `end` content.
- **The legend names a group, never a single control.**
- **The caller sets the invalid state** with `variant="error"` and `aria-invalid="true"`; the fieldset derives ids for its messages from its own `id`.
- **`class` goes to the element carrying daisyUI's class; form attributes go to the control**, and on the filter and the rating to every radio.
- **The toggle is a switch**, and **the range always writes `min` and `max`**.
- **The validator has no component**: it is a class added to a control, or to the OTP's input through `input_class`.
- **The calendar writes Cally's markup only** and ships no script.
- **The filter has no `<form>`**, takes its options as a list of values or pairs, and passes only `variant` and `size` to its buttons; its reset shows "×" and is named "Clear filter".
- **The rating takes colour through `variant` and shape through `shape`**; a read-only rating is one image named by its score; clearing submits an empty value.
- **The OTP defaults to six digits** and names itself with visually hidden text.

## Out of scope

- The validator: excluded. daisyUI defines it as a class added to an input, select or textarea, a modifier of other components; add it through a control's `class` or the OTP's `input_class`.
- Rendering a Django form or a bound field, and turning a field's errors or choices into values: the host project's.
- Any script: a checkbox's indeterminate state, Cally itself, and copying a chosen date into a form input are the host project's.
- daisyUI's other calendar libraries: excluded. React Day Picker is a React component, and Vanilla Calendar Pro is an empty `<div class="vc">` its script fills, so a component would add nothing.
- daisyUI's filter written as a `<form>` with a reset input: excluded, because a form cannot sit inside another form and a reset input clears every field in its form.
- A fieldset handing its name to the radios inside it, and a join adding `join-item` to the controls inside it: not part of the package today; proposed in https://github.com/django-mvp/daisy-cotton/pull/186.
- The conventions every component follows and `<c-icon>`: FS-001. The theme controller, a class on a checkbox or toggle: FS-002. A join holding an input and a button: FS-004. A `<c-kbd>` hint inside an input: FS-005.
- The gallery, its annotations, its linter and the demo that loads Cally: FS-009.

## Code

- `daisy_cotton/templates/cotton/form/input.html` (`<c-form.input>`), `form/textarea.html` (`<c-form.textarea>`), `form/select.html` (`<c-form.select>`), `form/checkbox.html` (`<c-form.checkbox>`), `form/radio.html` (`<c-form.radio>`), `form/toggle.html` (`<c-form.toggle>`), `form/range.html` (`<c-form.range>`), `form/file_input.html` (`<c-form.file-input>`), `form/label.html` (`<c-form.label>`), `form/fieldset.html` (`<c-form.fieldset>`)
- `daisy_cotton/templates/cotton/form/filter.html` (`<c-form.filter>`), `form/calendar.html` (`<c-form.calendar>`), `form/otp.html` (`<c-form.otp>`), `form/rating.html` (`<c-form.rating>`)
- `daisy_cotton/templatetags/daisy_cotton.py` (`count_range`, `filter_options`, `rating_items`, `checked_value`; `variation` and `unique_id`: FS-001)
- Tests: `tests/test_input.py`, `tests/test_textarea.py`, `tests/test_select.py`, `tests/test_checkbox.py`, `tests/test_radio.py`, `tests/test_toggle.py`, `tests/test_range.py`, `tests/test_file_input.py`, `tests/test_label.py`, `tests/test_fieldset.py`, `tests/test_form_controls.py`, `tests/test_form_field_removed.py`, `tests/test_filter.py`, `tests/test_calendar.py`, `tests/test_otp.py`, `tests/test_rating.py`, `tests/test_specialised_inputs.py`, and `tests/test_templatetags/test_daisy_cotton.py` (`TestCountRange`, `TestFilterOptions`, `TestRatingItems`, `TestCheckedValue`)
- `demo/templates/django_cotton_gallery/_extra_head.html` (loads Cally in the preview documents; FS-009)
- Docs: `README.md` (the component list, *Calendar*, *Scope & philosophy* on the validator and on the calendar's script), `CHANGELOG.md` (v0.1.0 Added and Removed), `docs/ROADMAP.md` (R7)
