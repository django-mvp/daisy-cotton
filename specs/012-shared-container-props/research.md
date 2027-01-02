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

## Planning notes, answered

### Start from the prototype

**Adopted.** The prototype branch settled the design and proved it against nesting, a component in between, a wrapper that shares and one that does not, generated defaults, `only`, context isolation and `<c-component is>`. The build rewrites it test-first: the prototype's functions become one class (Article X), its tests are rebuilt against the spec's scenarios, and two gaps the prototype never reached are closed. A named slot already rendered on the container must count as the container's value (the fieldset's description and errors given as slots), and `join` needs to know whether the join is the *nearest* enclosing component, which the prototype never asked.

### Package utilities belong in utils

**Adopted.** Everything that reads django-cotton's render state goes in `daisy_cotton/utils.py`. The two template tags stay in `daisy_cotton/templatetags/daisy_cotton.py`, beside the package's other tags, and call into it.

### Take every suggestion made while the feature was discussed

**Adopted, every one.** The fieldset shares its id for `aria-describedby` and a new `name` for radios; `join` makes buttons, inputs and selects add `join-item`; django-cotton is capped below 3.0. The survey of every component is recorded in the spec's scope and in `decisions.md`.

### Keep every read of django-cotton's internals in one place

**Adopted.** One class in `daisy_cotton/utils.py` holds every read of `cotton_data`, `Attrs`, `CottonVarsNode` and the template-path helper. A test asserts the render state has the shape the class expects and fails with a message naming django-cotton when it does not.

## What already exists

| Piece | Where the search stopped | Found |
|---|---|---|
| A way for a component to read an enclosing component's values | Django, django-cotton | Nothing. django-cotton documents no such mechanism; the request is open in its discussions. Django's context does not reach a component's slot content in the right order. New code. |
| The render stack itself | django-cotton | `cotton_data["stack"]`, one entry per component being rendered, with `key`, `attrs` and `slots`. Used, not rebuilt. |
| Working out a container's `<c-vars>` default | django-cotton | `CottonVarsNode.extract_vars(context, attrs, slots)`. Used, not rebuilt. |
| Finding a component's template from its name | django-cotton | `CottonComponentNode._candidate_template_paths`, the same order django-cotton renders with, including `index.html` and the snake-case fallback. Used, not rebuilt. |
| A tag that renders nothing and is found by scanning a template's top-level nodes | django-cotton's own `CottonVarsNode` does exactly this for `<c-vars>` | Same pattern for the sharing declaration. New code, a few lines. |
| Generating a unique value | this repo | `{% unique_id %}` in `daisy_cotton/templatetags/daisy_cotton.py`. Reused in tests for generated defaults. |
| Adding a class without duplicating it | django-cotton | `class:merge` in `<c-vars>` merges a component's base classes with the caller's. The join item class is added in the template next to the merged class, guarded so it appears once. |
| Test fixture components | this repo | `tests/fixtures/` already holds fixture apps (`catalog_first`, `catalog_second`). A third fixture app holds the components the tests need. |
| Rendering a component in a test | this repo | `cotton_render_string` and `cotton_render_string_soup` in `tests/conftest.py`. |
