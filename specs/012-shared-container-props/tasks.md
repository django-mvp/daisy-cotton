# Tasks: Components inside a container take its name or id without repeating it

**Input**: `specs/012-shared-container-props/` — spec.md, plan.md, research.md, decisions.md, planning-notes.md

**Organization**: by user story, in build order (plan.md "Story order"): US-2 first, because US-1's containers are built on it. Each `### Group` is one dispatch.

**Every group's done-check**: each acceptance scenario it covers has a test that fails when the behaviour is removed. Tests read structured markup (an attribute's value, a class list, the number of matching elements), never wording. Every existing test of a changed component passes unchanged (SC-001). Gallery lint stays clean (SC-003).

## Phase 1: User Story 2 — A developer shares their own component's props with the components inside it (P2)

### Group 1

- [ ] T001 [US2] `daisy_cotton/utils.py`: `InjectError`, `ProvideNode`, `Provided` (with `encloses`), `ComponentStack` per plan "`daisy_cotton/utils.py`", including the render-state guard. Tags `provide` and `inject` in `daisy_cotton/templatetags/daisy_cotton.py`. Fixture app `tests/fixtures/shared_props/` (an app with `templates/cotton/shared_props/`) added to `INSTALLED_APPS` in `tests/settings.py`, holding: a container sharing `name` with a generated default and rendering a reader inside its own template; a reader taking one value in `<c-vars>`; a reader taking all values with `as`; a reader asking for a prop not shared; a wrapper round `tabs` that shares under `tabs`; one that does not. Tests first in `tests/test_utils.py` (mechanism) covering US-2 scenarios 3–7 and every edge case in the spec that does not need a shipped container: nearest provider wins across nesting; a component in between is ignored, including one with a same-named prop; an attribute set to an empty string stays empty; a dynamic attribute arrives with its type through the `as` form, and as its text through a `<c-vars>` default; a container's class given by the page is not repeated after any number of reads; a named slot written after a reader still replaces the value the reader worked out; slot and own-template readers get the same generated value; `only`, context isolation on, `<c-component is>`, `{% cotton %}` syntax; `InjectError` naming the container, the shared name and the props; empty value and a false `Provided` with no provider; a named slot already rendered counts as the container's value; `encloses` true only for the nearest enclosing component; the guard raising `ImproperlyConfigured` naming django-cotton on a malformed stack entry; `{% provide %}` with no quoted name failing at compile time (in `tests/test_templatetags/test_daisy_cotton.py`).
- [ ] T002 [US2] `tabs/index.html` shares `name` and `tabs/tab.html` takes it (plan "Containers"), with their annotations (`@prop name` on tabs; the tab's `name` description says it defaults to the enclosing tabs' name), so US-2 scenarios 1 and 2 (the wrappers) can be tested against a shipped container. Tests in `tests/test_utils.py` for the two wrapper scenarios.
- [ ] T003 [US2] Documentation for the public tags: README section "Sharing a container's props": a table of the package's containers, with the `tabs` row now and a row added by each later group for the container it builds; a container and an inner component example that a test renders verbatim (US-2 scenario 8), the first-line load rule and the error seen when it is missed; *Scope & philosophy* line; CHANGELOG `Added`; CONTEXT.md *Container*, *Share*, *Read a shared value*; docstrings on every public name in `utils.py` and the two tags.
- [ ] T004 [US2] `pyproject.toml` caps django-cotton below 3 (`django-cotton>=2.9,<3`), `uv lock` refreshed, CHANGELOG `Changed` line. `deptry` passes.

## Phase 2: User Story 1 — A developer writes a group name or id once, on the container (P1)

### Group 2

- [ ] T005 [US1] Tabs, drawer, megamenu per plan "Containers": `drawer` shares `id` and `drawer.button` takes it, `megamenu` shares `id` and `megamenu.item` takes it (drop `required`, say why). Annotations: `drawer` and `megamenu` descriptions say they share their id with their items; `drawer.button` and `megamenu.item` say they take it. README rows for `drawer` and `megamenu`. Tests in `tests/test_tabs.py`, `tests/test_drawer.py`, `tests/test_megamenu.py`: US-1 scenarios 1–7 and the tabs, drawer and megamenu parts of 15. CHANGELOG `Changed` for `drawer.button` and `megamenu.item`.

### Group 3

- [ ] T006 [US1] `form/fieldset.html`: `name` prop rendered on the fieldset element, `{% provide "fieldset" id name description errors %}`, annotations including the slot-order limit. Tag `{% described_by %}` with its docstring. README row for `form.fieldset`, naming `{% described_by %}` for a project's own controls. Tests in `tests/test_fieldset.py` for the name on the element, and in `tests/test_templatetags/test_daisy_cotton.py` for `described_by`'s output with and without id, description and errors.
- [ ] T007 [US1] The eight single-element controls (`form.input`, `form.select`, `form.textarea`, `form.checkbox`, `form.radio`, `form.toggle`, `form.range`, `form.file_input`) point `aria-describedby` at the fieldset's description and errors on their form element unless given their own; `form.radio` takes the fieldset's `name`. Each control's `@description` says it points at the enclosing fieldset's description and errors; radio's `name` annotation says it defaults to the fieldset's name. Tests in each control's existing test module: US-1 scenarios 8–12 and the controls part of 15, including description given as a named slot before the control, and errors as a list.

### Group 4

Runs after Group 3: both edit `form/input.html` and `form/select.html`.


- [ ] T008 [US1] `join.html` provides `join`; `button.html`, `form/input.html` and `form/select.html` add `join-item` once when the join encloses them. Annotations: `join`'s description says its items join it without the class; the three components' descriptions say they join an enclosing join. Tests in `tests/test_join.py`: US-1 scenarios 13 and 14, a component given `class="join-item"` carrying it once, and each of the three outside a join without it (scenario 15). README row for `join`. CHANGELOG `Added` line for join items.

**Checkpoint**: full suite, pre-commit, deptry. Measure SC-004 (200 tabs, name written on each vs. taken from `tabs`) and record it in the pull request's test evidence.
