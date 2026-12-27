# FS-001 research

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/003-navigation-components/research.md (R1, R2: what a component reads, and hyphenated names)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/research.md (R5, R6: the caller's context, and a caller's `role`)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/005-action-components/research.md (R4, R5, R6: attributes given to a composed component, the caller's context, ids unique per render)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/006-content-display-components/research.md (R2, R3: hyphenated names, the caller's context)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/007-animated-display-components/research.md (R5: the caller's context)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/008-feedback-components/research.md (R4, R5, R6: attributes given to a composed component, falsy values, the caller's context)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/009-form-controls/research.md (R4: the Cotton behaviour the form controls rely on)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/010-specialised-inputs/research.md (R4: the Cotton and template behaviour the specialised inputs rely on)

Each section below keeps its own numbers. An R-number (a section of research), a D-number (a decision), and an FR-, SC- or US-number belong to the old specification named in its section's "From" line; a T-number names a task in that specification's task list, and an id such as SPEC-001, ARCH-002 or LAY-006 a finding of a design or code review of it. The old specifications are named by their numbers: 001 (the component gallery as the whole demo, now FS-009, whose story about describing the package on its own terms is FS-001's), 003 (navigation, now FS-003), 004 (layout, now FS-004, its mockups FS-008), 005 (actions, now FS-002), 006 and 007 (content display and animated display, now FS-005), 008 (feedback, now FS-006), 009 and 010 (form controls and specialised inputs, now FS-007). Where a section names another old specification in its old "FS-0NN" form, the number is replaced by the new specification that holds it, and an R- or D-number after it is still that old specification's own, kept in the new specification's research or decisions under the matching "From" line. Each section here is about a convention every component follows, and is also kept, whole, by the specification of the component family it came from. "Article" means an article of `CONSTITUTION.md`, and a tie-break one of the tie-breaks in the README's *Scope & philosophy*. `plan.md`, which the text names, belonged to the old specification's own folder. Issue and pull request numbers are this repository's. What the code does now, where it differs, is in [decisions.md](decisions.md), "Where the code differs".

## What a component reads from its caller and from the page

From 003.

### R1. A Cotton child cannot read its parent's attributes

`django_cotton/templatetags/_component.py:86` renders a component's children (`default_slot = self.nodelist.render(context)`) in the caller's context, before the parent's own `<c-vars>` are extracted (line 92 onwards). An item inside `<c-tabs>` or `<c-megamenu>` therefore never sees an attribute given to the parent.

The parent's attributes are reachable during that render through `cotton_data["stack"]` (same file, lines 31–38), but that is Cotton's internal bookkeeping, not an interface, and nothing in this package reads it.

The other side runs the opposite way. A component called inside another component's own template renders with the host's state still on the context (`_component.py:111-118`, no isolation by default), and a `<c-vars>` name with no default resolves from that scope (`_vars.py:80-82`). `<c-icon>` inside an item reads the item's `class`, and `<c-button>` inside the megamenu reads its `size` and `full`. The same applies to a page-context variable reaching a no-default name. `breadcrumbs/index.html` already calls its item with `only` for this reason.

**Consequence.** Anything an item needs from its parent is given to the item. This decides two designs:

- a radio tab is given its group's `name`, the way every native radio input is;
- a megamenu item is given the megamenu's id, so it can build its panel id from it (FR-026).

From 004.

### R5. Cotton reads a component's children in the caller's context

`django_cotton/templatetags/_component.py:86` renders the default slot before the component's own `<c-vars>` are extracted (FS-003's research, "From 003.", R1). Nothing in this feature needs a child to read its parent: `drawer.button` is given the drawer's id, `indicator.item` is placed through the parent's named slot, and `join` needs `join-item` on the child, which the caller passes as `class`.

None of this feature's templates call another component inside their own markup. The same fall-through reaches them from the page itself, though: a declared name with no default resolves from the caller's template context when the caller leaves it out (`_vars.py:80-82`, `_component.py:111-118`), while a quoted default shadows it (`_vars.py:73-77`, the reason `card/index.html:12` declares `title=""`). Hence the empty defaults in plan.md and D9.

From 005.

### R5. A declared name falls through to the page's context

As 004's research R5 and its D9 (FS-004): a name declared in `<c-vars>` with no default resolves from the caller's template context when the caller leaves it out, and a quoted default shadows it. `card/index.html` declares `title=""` for this reason. The button reads `href` without declaring it, so a page with an `href` variable in its context turns every `<c-button>` on it into a link with no `href` attribute. Every name this feature declares, except `class`, gets `=""`.

From 006.

### R3. A declared name falls through to the page's context

As 004's research R5 (FS-004) and 005's research R5 (FS-002): a name declared in `<c-vars>` with no default resolves from the caller's template context when the caller leaves it out. `title`, `caption`, `value`, `src` and `start` are all names a page is likely to have in its context. Every name this feature declares, `class` included, gets `=""`, and each component has one test rendering it inside a context that carries its declared names.

From 007.

### R5. A declared name falls through to the page's context

As 006's research R3 (FS-005): a name declared in `<c-vars>` with no default resolves from the caller's template context when the caller leaves it out. `value`, `image`, `header`, `footer` and `href` are all names a page is likely to have in its context. Every name this feature declares gets a default (`=""`, or `placement="start"` and `value="0"`), and each component has one test rendering it inside a context that carries its declared names.

From 008.

### R6. A declared name falls through to the page's context

As 006's research R3 and 007's research R5 (both FS-005): a name declared in `<c-vars>` with no default resolves from the caller's template context when the caller leaves it out. `value`, `label`, `text`, `content`, `icon`, `role`, `max` and `placement` are all names a page is likely to have in its context. Every name this feature declares gets a default, and each component has one test rendering it inside a context that carries its declared names.

## Declaring a name takes it out of the pass-through

From 003.

### R2. Hyphenated attribute names are declared as written and read with underscores

`django_cotton/templatetags/__init__.py:225` exposes every attribute with `-` replaced by `_`. `form/field.html` already declares `help-text` and reads `{{ help_text }}`. A landmark component can therefore declare `aria-label` in `<c-vars>`, which removes it from `{{ attrs }}`, and read `{{ aria_label }}` to fall back to its translated default. Without the declaration a caller's `aria-label` would reach the element a second time through `{{ attrs }}`, after the component's own default, and the browser would keep the first one. That is the case for `breadcrumbs` today, so FR-006's "the caller can override" does not yet hold there.

From 004.

### R6. A caller's `role` without a duplicate attribute

A name declared in `<c-vars>` is removed from `{{ attrs }}` (`django_cotton/templatetags/_vars.py:78` and `:82`, `attrs.exclude_from_string_output`, the mechanism the existing `class` merge relies on, `tests/test_class_attribute_merge.py`). Declaring `role` on `divider` and `join` and writing `role="{% if role %}{{ role }}{% else %}…{% endif %}"` gives exactly one `role` attribute whichever wins. The same mechanism `aria-label` uses on 003's landmarks (FS-003; its research R2).

From 006.

### R2. A hyphenated attribute must be declared hyphenated

Probed with a throwaway component under Cotton 2.6.1:

| Declared in `<c-vars>` | Caller writes | Variable | Left in `{{ attrs }}` |
|---|---|---|---|
| `pin_rows=""` | `pin-rows` | `pin_rows` = True | `pin-rows` (leaks onto the element) |
| `pin-rows=""` | `pin-rows` | `pin_rows` = True | nothing |
| `pin-rows=""` | `pin-rows="lg"` | `pin_rows` = "lg" | nothing |

Cotton exposes a hyphenated attribute under its underscored name either way, but strips it from the pass-through only when the declaration is spelled the way the caller writes it. `image-full`, `pin-rows`, `pin-cols` and `snap-icon` are therefore declared hyphenated and read underscored. `tests/test_declared_attributes.py` already accepts both spellings (`spellings = {name, name.replace("-", "_")}`).

## Attributes given to a component another component draws

From 005.

### R4. Cotton's `:attrs` wins over literal attributes on the same tag

Probed with a throwaway component holding `<c-button size="lg" circle tabindex="0" :attrs="attrs" />`: a caller's `size="sm"` rendered `btn-sm`, and with no caller `size` it rendered `btn-lg`. Attributes spread through `:attrs` replace literal ones of the same name. So the FAB can give its trigger `size="lg"` and `circle` as defaults, and a caller's own `size` still reaches the button.

The same probe showed `circle` reaching the button as a raw HTML attribute. It is not declared on the button today; this feature declares it.

From 008.

### R4. Alpine attributes and translated names reach `<c-button>`

Checked against django-cotton 2.7.2 by rendering through the compiler:

- `<c-button @click="show = false">` and `<c-button x-on:click="show = false">` both arrive on the `<button>` unchanged through `{{ attrs }}`.
- `{% trans "Dismiss" as dismiss_label %}` before the tag, then `aria-label="{{ dismiss_label }}"`, puts the translated string on the button.

So the alert's dismiss control can be a `<c-button>` with no change to the button.

## The values Cotton hands a component

From 008.

### R5. Values that are falsy but meaningful

A progress value of `0` is a real value. Given as a literal attribute (`value="0"`) Cotton passes the string `"0"`, which is truthy. Given dynamically (`:value="done"` with `done = 0`) it passes the integer `0`, which a bare `{% if value %}` treats as absent and would turn a 0% bar into an indeterminate one. The progress template tests for an empty value (`{% if value != "" %}` or equivalent), not truthiness, and a test covers `:value` with `0`. The radial progress always writes its value, so it is unaffected.

From 009.

### R4. Cotton behaviour this plan relies on

Checked by rendering through the compiler (probe templates, removed afterwards):

- A bare boolean attribute (`checked`, `disabled`, `required`) given to a component and not declared reaches `{{ attrs }}` as a bare attribute: `<c-x name="q" checked disabled required aria-invalid="true">` renders `name="q" checked disabled required aria-invalid="true"`. So the native states pass through with nothing declared (FR-005, FR-009).
- A named slot declared in `<c-vars>` with an empty default (`start=""`) is empty unless the caller fills it, and `{% if start or end %}` chooses the wrapped form (the navbar's pattern).
- `:errors="['a', 'b']"` arrives as a list (probe; Django's `ErrorList` is a `list` subclass whose `__str__` renders HTML, `django/forms/utils.py`, so it never equals its own `stringformat:"s"`). `errors="one"` arrives as a string. `{% if errors == errors|stringformat:"s" %}` tells the two apart, as `form.field` did, and a Django `ErrorList` takes the list branch, iterates its messages and autoescapes each one. An empty list renders nothing.
- A declared name with a default does not fall through to a page variable of the same name: a context carrying `type`, `start` and `errors` leaves the component's own defaults in place (006's research R3, FS-005).
- Slot content keeps the whitespace the caller wrote, so `<c-form.textarea>  Hello  </c-form.textarea>` gives the value `  Hello  `. The textarea writes `{{ slot }}` with nothing around it, and the description says the slot is the value exactly as written.
- `<c-form.file-input>` resolves to `file_input.html`, the rule 007 recorded for `hover_gallery.html` (FS-005; [decisions.md](decisions.md), "Template file names").

## The shared template tags

From 005.

### R6. A unique panel id needs a template tag

Django templates have no way to make an id unique per render. FR-019 needs one for every dropdown whose caller gives no `id`, and the id is used twice (the panel's `id` and the trigger's `popovertarget`) plus once more for the anchor name. A `simple_tag` in the existing `daisy_cotton` library, `{% unique_id "dropdown" as panel_id %}`, returns `dropdown-` plus eight hex characters of a `uuid4`. It is the feature's only new Python. `forloop.counter`-style counters would repeat across two includes on one page, and a hash of the slot would repeat for two dropdowns with the same menu.

From 010.

### R4. Cotton and template behaviour this plan relies on

Taken from 009's research R4 (FS-007; above, "The values Cotton hands a component") and this package's existing templates:

- A bare boolean attribute that is not declared reaches `{{ attrs }}` as a bare attribute. A declared one arrives as `True`.
- A declared name with a default does not fall through to a page variable of the same name.
- `:options="[...]"` arrives as a Python list, and `options="..."` as a string.
- The package's `unique_id` tag already generates ids (`dropdown`, `menu`, `table`), so a generated `name` and the filter reset's hidden-label id use it.
- Django's template language cannot build a numeric range or tell a pair from a plain value. The three loops this feature needs (OTP boxes, calendar months, rating items) and the filter's option shapes need a small Python tag each, in `daisy_cotton/templatetags/daisy_cotton.py` beside `variation` and `unique_id`.
