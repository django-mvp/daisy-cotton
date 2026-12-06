# Decisions — 012 shared container props

Rationale too long for the spec's clarifications.

## Provide and inject, not a lookup by component name or by prop name

Five shapes were weighed against the containers in this package and against a real wrapper in a package that uses it (a pagination component that renders `join` round its slot):

| Shape | Outcome |
|---|---|
| Every prop of every ancestor flows into every descendant | Rejected. Every prop leaks; the breadcrumbs component already had this bug, where every item received the trail's `class`. |
| Read the direct parent | Rejected. Any component placed in between (a tooltip) changes the answer. Vue documents `$parent` as discouraged for the same reason. |
| Look the ancestor up by its component name | Rejected. Dotted and hyphenated names cannot be written as template variables, and a wrapper that passes its slot through is never on the render stack under the container's name, because django-cotton renders the slot before the wrapper's template. |
| Look up the nearest ancestor that was given a prop of that name (Laravel Blade's `@aware`) | Rejected. Wrappers work, but `<c-drawer id="nav"><c-card id="profile"><c-drawer.button>` would open `profile`. `id` and `name`, the props this feature shares, collide most. |
| The container declares what it shares under a name; a component reads it by that name (Vue provide/inject, React context, django-components) | Chosen. Passes every case above, and nothing is shared unless the container says so. |

## Defaults are shared, and worked out once

Blade's `@aware` documents that a parent's defaults cannot be read. django-cotton has the same timing, since the slot renders before the container's `<c-vars>`. This feature reads them anyway: when a component asks for a shared prop the page did not set, the container's `<c-vars>` default is worked out and written onto the container's attributes, so the container uses that same value when its own template renders. A generated id is therefore generated once. The prototype's tests prove it for a component in the slot and one in the container's own template.

## Errors are not TemplateSyntaxError

django-cotton catches a `TemplateSyntaxError` raised inside a `<c-vars>` default and renders the tag as text. Asking for a prop a container does not share therefore raises an error django-cotton does not catch, so the mistake cannot pass silently.

## Out: accordion, dock.item, multi-element controls, checkboxes

- Accordion has no container component; adding one is a new component.
- `dock.item` becomes a drawer toggle only when given `toggle`. Defaulting `toggle` to the enclosing drawer's id would turn every dock item inside a drawer into a toggle.
- `form.rating`, `form.filter`, `form.otp` and `form.calendar` render several elements; their description belongs on their own group.
- Checkboxes in one fieldset are as often separate fields as one, so the fieldset's name goes to radios only.

## join-item only for the join's own items

A component takes `join-item` only when the nearest enclosing component is the join. A button inside a dropdown inside a join belongs to the dropdown. The render stack says which component encloses which, so this is decidable without guessing.

## Fieldset slots written after the controls

django-cotton renders the fieldset's slot in source order before the fieldset's template. A description or errors named slot written after the controls has not rendered when they do, so they cannot reference it. Attributes, and named slots written first, are referenced. The fieldset's annotation documents it.
