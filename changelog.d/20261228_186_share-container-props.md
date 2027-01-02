### Added

- The `{% provide %}` and `{% inject %}` template tags. A component shares some of its props, under a
  name, with the components inside it, and they read them: see "Sharing a container's props" in the
  README.
- `tabs` takes a `name`. Each `tabs.tab` inside it that sets no name of its own is a radio tab in that
  group, so the group is named once.
- `button`, `form.input` and `form.select` placed directly inside a `join` take daisyUI's `join-item` class on their
  root element (the wrapping label when `start` or `end` is filled), once even when the page already gave it. A button
  inside a dropdown inside a join does not take it.
- `form.fieldset`'s `name` is rendered on the fieldset element.
- Controls inside a `form.fieldset` with an id point `aria-describedby` at its description and errors, and the new
  `described_by` tag gives those ids for your own controls.
- `form.radio` inside a `form.fieldset` with a name takes the fieldset's name.

### Changed

- `drawer.button` takes the id of the `drawer` it sits in, so it needs no `drawer` attribute inside one. Outside a
  drawer it still needs `drawer`.
- `megamenu.item` takes the id of the `megamenu` it sits in, so it needs no `megamenu` attribute inside one. The
  attribute is no longer marked required, and an item outside a megamenu still needs it.
- django-cotton is now required as `>=2.9,<3`. The tags read django-cotton's render state, which a
  new major version may change.
