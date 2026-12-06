# Research — 012 shared container props

## Assumptions checked

Run on 2026-12-06 against django-cotton 2.9.0, the version the lock file installs.

| Assumption | Check | Result |
|---|---|---|
| django-cotton renders a component's slot before its `<c-vars>` and template | `CottonComponentNode.render` in 2.9.0: the stack entry is pushed (line 260), the slot nodelist is rendered (line 296), then vars are extracted (line 305) | Holds. A component in the slot sees the container on the stack with only the attributes written on its tag. |
| Every component rendering sees the render stack, including `only` | `component_state` carries `cotton_data` (line 317); the prototype's tests render with `only` and with context isolation on | Holds. |
| A tag can be used in a `<c-vars>` default | The compiler hoists `<c-vars>` to the top of the template, after leading `{% load %}` tags only (`leading_load_tags_pattern`) | Holds only when the library is loaded on the first line. With a comment before the load, the default renders as literal text. The spec requires the documentation to say so. |
| An error raised in a `<c-vars>` default reaches the developer | `_vars.py` line 136 catches `TemplateSyntaxError`, `ValueError` and `SyntaxError` and falls back to the raw text | Does not hold for those types. The prototype raises a `LookupError` subclass, which reaches the developer. |
| Existing tabs, drawer and megamenu behaviour survives the change | The prototype branch's `test_tabs.py`, `test_drawer.py` and `test_megamenu.py` with the new tests | 103 passed; the full suite, 2516 passed. |
| The fieldset renders `<id>-description` and `<id>-errors` only when it has an id and that part | `form/fieldset.html` | Holds. |
| daisyUI's join items are buttons, inputs and selects | daisyUI's join page: every `join-item` example is on `btn`, `input` or `select` | Holds. |
| The overhead is small | 200 radio tabs, name written on each vs. taken from `tabs` | 9.3 ms vs. 12.9 ms per render in the prototype. |
