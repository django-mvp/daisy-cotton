# Decisions — 012 shared container props

Rationale too long for the spec's clarifications.

## D1 Provide and inject, not a lookup by component name or by prop name

Five shapes were weighed against the containers in this package and against a real wrapper in a package that uses it (a pagination component that renders `join` round its slot):

| Shape | Outcome |
|---|---|
| Every prop of every ancestor flows into every descendant | Rejected. Every prop leaks; the breadcrumbs component already had this bug, where every item received the trail's `class`. |
| Read the direct parent | Rejected. Any component placed in between (a tooltip) changes the answer. Vue documents `$parent` as discouraged for the same reason. |
| Look the ancestor up by its component name | Rejected. Dotted and hyphenated names cannot be written as template variables, and a wrapper that passes its slot through is never on the render stack under the container's name, because django-cotton renders the slot before the wrapper's template. |
| Look up the nearest ancestor that was given a prop of that name (Laravel Blade's `@aware`) | Rejected. Wrappers work, but `<c-drawer id="nav"><c-card id="profile"><c-drawer.button>` would open `profile`. `id` and `name`, the props this feature shares, collide most. |
| The container declares what it shares under a name; a component reads it by that name (Vue provide/inject, React context, django-components) | Chosen. Passes every case above, and nothing is shared unless the container says so. |

**ADR:** docs/adr/0003-containers-share-props-through-cotton-render-stack.md

## D2 Defaults are shared, and worked out once

Blade's `@aware` documents that a parent's defaults cannot be read. django-cotton has the same timing, since the slot renders before the container's `<c-vars>`. This feature reads them anyway: when a component asks for a shared prop the page did not set, the container's `<c-vars>` default is worked out and stored as one of the container's named slots, so the container's own `<c-vars>` uses that same value and a named slot the page writes later still replaces it (D7). A generated id is therefore generated once. The prototype's tests prove it for a component in the slot and one in the container's own template.

**ADR:** docs/adr/0003-containers-share-props-through-cotton-render-stack.md

## D3 Errors are not TemplateSyntaxError

django-cotton catches a `TemplateSyntaxError` raised inside a `<c-vars>` default and renders the tag as text. Asking for a prop a container does not share therefore raises an error django-cotton does not catch, so the mistake cannot pass silently.

**ADR:** none — the reason is recorded in `InjectError`'s docstring beside the code, and nothing else depends on it.

## D4 Out: accordion, dock.item, multi-element controls, checkboxes

- Accordion has no container component; adding one is a new component.
- `dock.item` becomes a drawer toggle only when given `toggle`. Defaulting `toggle` to the enclosing drawer's id would turn every dock item inside a drawer into a toggle.
- `form.rating`, `form.filter`, `form.otp` and `form.calendar` render several elements; their description belongs on their own group.
- Checkboxes in one fieldset are as often separate fields as one, so the fieldset's name goes to radios only.

**ADR:** none — a scoping choice for this feature, recorded in the spec.

## D5 join-item only for the join's own items

A component takes `join-item` only when the nearest enclosing component is the join. A button inside a dropdown inside a join belongs to the dropdown. The render stack says which component encloses which, so this is decidable without guessing.

**ADR:** none — local to the join components and recorded in their annotations.

## D6 Fieldset slots written after the controls

django-cotton renders the fieldset's slot in source order before the fieldset's template. A description or errors named slot written after the controls has not rendered when they do, so they cannot reference it. Attributes, and named slots written first, are referenced. The fieldset's annotation documents it.

**ADR:** none — a documented limit of the fieldset, recorded in its annotation.

## D7 Design review outcomes

The design review found one high and three medium faults in how a container's values are read, all fixed in `plan.md` before any code:

- A default worked out for a reader is stored as a slot of the container, not an attribute, because an attribute would override a named slot the page writes later in the container (the fieldset's errors would vanish).
- The default is worked out on a copy of the container's attributes, because `class:merge` writes back into the attributes it is given.
- A reader inside the container's own template reads values the container recorded on its stack entry when its sharing declaration rendered, not the template context, which `only` and context isolation replace.
- Group 4 runs after Group 3, since both edit the input and select templates.

Annotations for every changed component and the test locations that mirror the source tree were added to the tasks. The spec's edge case on dynamic attributes is met through the `as` form: a value read as a `<c-vars>` default is rendered to text by django-cotton, which is a property of `<c-vars>`, not of this feature.

**ADR:** none — corrections to this feature's plan, nothing downstream inherits them.

## D8 The mechanism is public and reads undocumented django-cotton state

Two template tags let any component share props with the components inside it, built on django-cotton's render stack, which django-cotton does not document. The choice of provide/inject over the other shapes is recorded at the top of this file.

**ADR:** docs/adr/0003-containers-share-props-through-cotton-render-stack.md

## D9 Two existing tests rewrapped for line length

`tests/test_input.py::TestInputWrapped::test_inner_input_carries_no_class` and `tests/test_select.py::TestSelectWrapped::test_inner_select_carries_no_class` had their template string split over two lines so the files pass the line-length lint after this feature's additions. The concatenated string is identical and no assertion changed.

**ADR:** none — a formatting change to two tests, nothing downstream inherits it.
