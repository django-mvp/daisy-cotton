# Implementation Plan: Components inside a container take its name or id without repeating it

**Branch**: `012-shared-container-props` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

**Input**: `specs/012-shared-container-props/spec.md`, `research.md`, `decisions.md`, `planning-notes.md`

## Summary

Two template tags, `{% provide %}` in a container's template and `{% inject %}` in the components inside it, backed by one `ComponentStack` class in `daisy_cotton/utils.py` that reads django-cotton's render stack. Five containers adopt it: `tabs`, `drawer`, `megamenu`, `form.fieldset` and `join`. django-cotton is capped below 3.0.

## Technical Context

- **Language**: Python 3.12+, Django 5.2+, django-cotton 2.9 to below 3.0.
- **Runtime dependencies**: unchanged apart from the cap.
- **Testing**: pytest with pytest-django, `tests/settings.py`, the `cotton_render_string` fixtures in `tests/conftest.py`. Components the tests need live in a new fixture app, `tests/fixtures/shared_props/templates/cotton/shared_props/`, added to `INSTALLED_APPS` in the test settings, as the prototype did. A `TEMPLATES` `DIRS` entry is not used: it changes how the gallery resolves component names and breaks the demo tests (found on the prototype).
- **Performance**: a container's shared names are worked out once per container per render and kept on its stack entry. SC-004 is measured, not unit-tested (a timing assertion is flaky in CI): the measurement goes in the pull request's test evidence.

## Constitution Check

| Article | How the plan meets it |
|---|---|
| II Simplicity | Two tags and one class. No registry, no settings, no new dependency. |
| III Anti-Abstraction | One mechanism with five present uses in this feature. |
| IV Integration-First | Every acceptance scenario renders real components through the Cotton compiler, as a host project's template would. |
| VI Documentation | README developer section and *Scope & philosophy* line, CHANGELOG `Added` and `Changed`, CONTEXT.md terms, annotations on every changed component, docstrings on every public name. |
| VII Dependency discipline | No new dependency. `deptry` passes. The cap on django-cotton is the only change to the dependency list. |
| X Cohesion | Every read of the render stack is a method of `ComponentStack`. The tags only parse arguments and call it. |
| XI Agnostic of every adopter | Nothing names a project. The wrapper scenario uses the test fixture app's own component. |
| XIII One attribute vocabulary | New props reuse names the components already use: `name` on `tabs` and `form.fieldset`. |
| XIV Compose through Cotton components | No markup copied between components. |
| XV Documents itself for the gallery | Every new or changed prop has its `@prop` line; gallery lint stays clean (SC-003). |

## Design

### `daisy_cotton/utils.py`

```python
class InjectError(LookupError): ...   # not TemplateSyntaxError: django-cotton swallows that in a <c-vars> default

class ProvideNode(Node):              # {% provide "name" prop … %}; renders ""
    name: str
    props: tuple[str, ...]

class Provided:                       # what one container shares; falsy when none found
    def __bool__(self) -> bool
    def __getitem__(self, prop) -> Any     # raises InjectError for a prop not shared
    def get(self, prop, default="") -> Any
    encloses: bool                    # True when the container is the nearest enclosing component

class ComponentStack:
    def __init__(self, context): ...       # reads context["cotton_data"]["stack"]
    def find(self, name) -> Provided       # nearest enclosing provider of name, skipping the asking component
    # also: provides(frame), template(frame), resolve(frame, prop), vars_nodes(frame)
```

- **`find(name)`** walks the stack from the entry below the asking component (the top entry is the component whose template or `<c-vars>` is rendering) towards the root. For each entry it reads the shared names from that component's template once and keeps them on the entry under a key of this package's own (`daisy_cotton_provides`), so a container's template is looked up once per render, not once per child. The first entry that provides `name` wins. `encloses` is whether that entry sits directly below the asking component.
- **`template(frame)`** loads the component's template with `select_template(CottonComponentNode._candidate_template_paths(key, attrs.get("is")))`, the same candidates in the same order django-cotton renders with, cached in `context.render_context` for the render. `<c-component is="…">` resolves through the same `is` argument.
- **`resolve(frame, prop)`**, in this order:
  1. The attribute written on the container's tag (`frame["attrs"].dict`), including an empty string.
  2. A named slot the container has already rendered (`frame["slots"]`): the fieldset's description or errors given as a slot written before the controls.
  3. Values the container recorded while its own template renders. `ProvideNode.render(context)` runs at the top of the container's template, after its `<c-vars>`, and writes the resolved value of each shared prop onto the container's stack entry (the top entry at that moment) under `daisy_cotton_values`. A component inside the container's own template reads that record. It does not search the template context, which `only` and context isolation replace.
  4. Otherwise the container is still rendering its slot. Its top-level `CottonVarsNode`s' `extract_vars(context, copy, dict(frame["slots"]))` gives the default, run on a copy of the container's `Attrs` because `class:merge` writes the merged class back into the attributes it is given and would repeat the base classes on every read. The value is written into the container's **slots** (`frame["slots"][prop] = value`), not its attributes. django-cotton lets a named slot override a `<c-vars>` default and lets an attribute override a named slot, so a value stored as a slot is used by the container's `<c-vars>` (a generated id is worked out once), and a named slot the page writes later in the container still replaces it.
- **Render-state guard**: `ComponentStack.__init__` checks that each stack entry is a dict with `key`, `attrs` (with `.dict`) and `slots`, and raises `ImproperlyConfigured` naming django-cotton and the installed version when one is not. A test feeds it an entry of the wrong shape.

### `daisy_cotton/templatetags/daisy_cotton.py`

- `{% provide "name" prop … %}`: a compile-time tag returning `ProvideNode`. A missing or unquoted name is a `TemplateSyntaxError` at compile time, where django-cotton does not swallow it. Tag parsing and output are tested in `tests/test_templatetags/test_daisy_cotton.py`; the mechanism in `tests/test_utils.py`.
- A single value read in `<c-vars>` reaches the component as text, because django-cotton renders a templated `<c-vars>` default to a string. A typed value (a list, an object) is read with the `as` form.
- `{% inject "name" "prop" %}` returns one value (empty string when nothing provides the name). `{% inject "name" as var %}` stores the `Provided`. A `simple_tag(takes_context=True)`.
- Docstrings say the library must be loaded on the template's first line when either tag is used in `<c-vars>`.

### Containers

| Template | Change |
|---|---|
| `tabs/index.html` | `name=""` in `<c-vars>`, `{% provide "tabs" name %}`, `@prop name`. |
| `tabs/tab.html` | `{% load daisy_cotton %}` first line; `name="{% inject 'tabs' 'name' %}"`; annotation. |
| `drawer/index.html` | `{% provide "drawer" id %}`. |
| `drawer/button.html` | load first; `drawer="{% inject 'drawer' 'id' %}"`; annotation says it is taken from the enclosing drawer, needed outside one. |
| `megamenu/index.html` | `{% provide "megamenu" id %}`. |
| `megamenu/item.html` | load first; `megamenu="{% inject 'megamenu' 'id' %}"`; drop `required` from its annotation and say why. |
| `form/fieldset.html` | `name=""` in `<c-vars>`, rendered as `name="…"` on the fieldset element when given; `{% provide "fieldset" id name description errors %}`; annotations, including the slot-order limit. |
| the eight single-element controls | load first; `{% inject "fieldset" as fieldset %}` in the body; on the form element, `aria-describedby` from a new `{% described_by fieldset %}` tag when the page gave none. `form.input` and `form.select` put it on the inner `<input>`/`<select>`, not the wrapping `<label>`. |
| `form/radio.html` | additionally `name="{% inject 'fieldset' 'name' %}"` in `<c-vars>`, rendered on the input only when set, so a radio given `name` through its attributes today renders the same. |
| `join.html` | `{% provide "join" %}` (shares no props: being a join is the information). |
| `button.html`, `form/input.html`, `form/select.html` | `{% inject "join" as join %}`; add `join-item` to the root element's class when `join.encloses` and the merged class does not already contain it. |

- **`{% described_by fieldset %}`** (in `daisy_cotton/templatetags/daisy_cotton.py`, tested in `tests/test_templatetags/test_daisy_cotton.py`, which mirrors that module): returns `"<id>-description <id>-errors"`, each part only when the fieldset has an id and that value, else `""`. Eight controls share it, so it is a tag, not eight copies of the condition.
- **Own `aria-describedby` wins**: the page's value reaches the control through `attrs` as `aria-describedby`. A control renders the fieldset's only when `attrs` carries none. Each control's test covers both.

### Package

- `pyproject.toml`: `django-cotton>=2.9,<3`. `uv lock` refreshed.
- README: a section "Sharing a container's props" (the table of containers, then building your own container and inner component, the first-line load rule and the error a developer sees), and the *Scope & philosophy* line. CHANGELOG: `Added` (tags, `tabs` name, fieldset name, join items), `Changed` (`drawer.button` and `megamenu.item` take their container's id; django-cotton cap). CONTEXT.md: *Container*, *Share*, *Read a shared value*.

## Story order

US-2 is built first: it is the mechanism US-1's containers are built on, and its tests pin the mechanism with fixture components before any shipped component depends on it. Then US-1 in three groups.

## Risks

- django-cotton's render state changes in a 2.x release. The guard raises a clear error; the cap stops a 3.0 from being installed.
- The fieldset's named slots written after the controls are not referenced (documented in the spec and on the fieldset).
