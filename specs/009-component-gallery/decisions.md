# FS-009 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/decisions.md (all of it except "What counts as naming a host or consumer", which is in FS-001's decisions: the opening, the folder-component 404, Alpine in the demo, demo and tests in scope, themes, and D1 to D4)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/spec.md (its Clarifications, session 2026-09-26: Q1 to Q4 and Q7; Q5 and Q6 are in FS-001's decisions)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/002-gallery-lint/decisions.md (all of it: the opening, the seven unnumbered decisions, and D1 to D6)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/002-gallery-lint/spec.md (its Clarifications, session 2026-09-26, every question and answer)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/008-feedback-components/decisions.md (D7 only, the demo loading Alpine's browser build; also in FS-006's decisions)

Each section below keeps its own numbers. A D-, FR-, SC- or US-number belongs to the old specification named in the section's "From" line: 001 (the gallery demo, written for issue #10) and 002 (the gallery annotations and linter, written for issue #11), which are both now FS-009, 008 (the feedback components, issue #17), now FS-006, and 010 (the specialised inputs, issue #19), now FS-007. "US4, scenario 4" in a section from 002 is 002's user story 4. A T-number names a task in that old specification's task list. A file the text names on its own (`spec.md`, `decisions.md`, `plan.md`) belonged to that old specification's folder. Where the text names another old specification by number it means that old file. An "Article" is an article of `CONSTITUTION.md`. Issue and pull request numbers are this repository's. "Main" means the main branch as it stood when the text was written, and versions are the ones installed then: the gallery locked now is django-cotton-gallery 1.1.0. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 001.

Ambiguities resolved while writing the specification. Each one is also recorded under Clarifications in `spec.md`.

From 002.

Ambiguities in issue #11 resolved while writing the spec, with the reasoning behind each choice.

The clarifications of both specifications, session 2026-09-26, are each placed under their topic below, in the words the spec recorded them in.

## The demo is the gallery alone

From 001.

Clarifications, session 2026-09-26:

- Q: The issue lists six documents. Do the demo and the tests also stop naming django-mvp? → A: Yes. Constitution Article XI covers the demo, the tests and the dependency list, and the test settings can't import django-mvp's configuration once it isn't installed. Sample text in a test (a `pip install django-mvp` code line) becomes a neutral command.
- Q: Which themes does the switcher offer? → A: The ten the demo offers today: light, dark, cupcake, emerald, corporate, synthwave, dracula, business, night and winter. Between them they cover light, dark and heavily tinted palettes.

### Demo and tests are in scope too

The issue lists six documents. Article XI names the demo, the tests and the dependency list as well, and the test settings currently import django-mvp's configuration from the demo settings, so dropping the dependency forces the change anyway.

### Themes

The switcher keeps the demo's current ten themes. That list was chosen to cover light, dark and heavily tinted palettes, and nothing in the issue asks for a different set.

### D1 Preview assets come from the gallery's head partial, scoped to previews

The gallery's URL-list settings load assets into its own interface page as well as the previews, and daisyUI's base styles would restyle the gallery's chrome. The demo supplies `django_cotton_gallery/_extra_head.html`, whose script loads daisyUI, Tailwind's browser build and Alpine only into preview documents.

**ADR:** none — a demo configuration detail, nothing in the package inherits it

### D4 daisyUI loads as stylesheets, and the theme switcher is pinned in place

At story acceptance the head partial loaded daisyUI's CDN files through `<script>` tags. jsDelivr serves them as `text/css` with `nosniff`, so browsers refused them and previews rendered without daisyUI, and `themes.js` does not exist. The test only checked that the URLs appeared, so it passed. Fixed directly as a two-line change: `<link rel="stylesheet">` for `daisyui@5` and `daisyui@5/themes.css`, with a test that fails on the script form. The theme `<select>` also carried daisyUI classes on a page without daisyUI and was appended to the end of the body, so it is now placed with inline styles in the top-right corner. Fixed directly rather than sent back for another implementation pass because both are single-line corrections with no design content.

**ADR:** none — a demo configuration correction

## Alpine on the gallery's pages

From 001.

Clarification, session 2026-09-26:

- Q: Does "a bare Cotton and daisyUI page" rule out Alpine in the demo? → A: No. Alpine is a script, not a host package. The demo loads it so `alert`'s dismiss button works in the gallery, which is exactly what a project using the component does. The package itself still ships no JavaScript.

### Alpine in the demo

The issue asks for a "bare Cotton and daisyUI page" and also for the docs to say `alert`'s dismiss button needs Alpine. A demo without Alpine would show a dismiss button that does nothing, in a gallery whose job is showing how components behave. Alpine isn't a host package, and loading it is what any project using `dismissible` must do anyway. The package still ships no JavaScript.

From 008.

### D7 — The demo loads Alpine's browser build

The browser check found that no dismiss button worked in the gallery. The demo loaded `https://cdn.jsdelivr.net/npm/alpinejs@3`, which jsDelivr resolves to Alpine's CommonJS build (`dist/module.cjs.js`), and in a browser that throws "module is not defined", so Alpine never started. The spec assumes the demo runs Alpine so the dismissible alert works in the gallery, and FS-009 required it. The URL now names Alpine's browser build, `alpinejs@3/dist/cdn.min.js`, with a test in `tests/test_demo.py` that failed first. It was made directly rather than sent back for another implementation pass: one URL and one test, found during the browser check.

**ADR:** none — a fix to the demo's asset URL.

## The folder-component links

From 001.

Clarifications, session 2026-09-26:

- Q: Why do the sidebar links for `card`, `dock` and the other folder components return 404: this repository's configuration, or the gallery? → A: The gallery. django-cotton-gallery 1.0.0, the latest release, lists `card/index.html` under the name `card` and links to `/django-cotton-gallery/card/`, but the page behind that link looks only for `card.html` and never falls back to `card/index.html` the way Cotton does. The defect is still on the gallery's main branch, and no setting here changes either side. Six links are affected today: `avatar`, `breadcrumbs`, `card`, `dock`, `dropdown` and `mockup/code`.
- Q: What does this repository do about those six links? → A: It doesn't work around the defect. Moving templates out of their folders would reshape the package to suit a development tool. A test checks that every sidebar link opens its component, and for folder components that test is skipped with a reason naming the tracking issue. The implementation files that issue in this repository, and the maintainer decides whether it goes to django-cotton-gallery. When a gallery release carries the fix, the dev dependency's minimum goes up and the skip comes out.

### The folder-component 404 is a gallery defect, and gets no local workaround

Reproduced on main with the demo's own settings: every sidebar link returns 200 except `avatar`, `breadcrumbs`, `card`, `dock`, `dropdown` and `mockup/code`, which return 404. The gallery's catalog scanner treats `<dir>/index.html` as a component named `<dir>`. Its path resolver (`core/catalog/resolver.py` in django-cotton-gallery 1.0.0, unchanged on its main branch) builds only `<dir>.html` and raises "not found" when that file is missing. `/django-cotton-gallery/card/index/` works because the resolver then finds `card/index.html` directly. No setting in this repository touches either code path.

Two local fixes were available and both were rejected:

- Flattening `card/index.html` to `card.html`, and likewise for the others, reshapes the package's template layout around a bug in a development tool. `dock` and `breadcrumbs` would end up split across a file and a folder.
- Overriding the gallery's sidebar or detail view in the demo forks the gallery's code for a defect that is a few lines from being fixed at its source.

Instead the test covers every link, skips the folder cases with a reason naming the tracking issue filed in this repository, and the dev dependency's minimum is raised once a fixed release exists. Skipped rather than expected-failure, so a later reader can see why without decoding pytest's xfail semantics.

### D2 FR-009 tracks the gallery defect in this repository

The merged specification's FR-009 still said the defect would be reported to django-cotton-gallery. The maintainer's rule is that implementation files issues here and he decides what goes upstream, and the rest of the spec was already corrected to say so. FR-009 is amended to match in this branch.

**ADR:** none — a process rule, not an architectural decision

## What passes the gallery lint

From 002.

Clarifications, session 2026-09-26:

- Q: Which linter findings fail the build? → A: Errors and warnings fail. Hints do not. That is the constitution's rule (Article XV), and it matches the linter's own `--warnings-as-errors` switch. Hints are heuristics by the tool's own description, and some are unavoidable. For example, `form.field` reads `{{ help_text }}`, which Cotton derives from its declared `help-text` attribute, and the linter flags that as undeclared.
- Q: The linter checks `@prop` annotations against `<c-vars>`. It does not check that a component has a `@description`, that a rendered default slot has a `@slot`, or that each annotation stays on one line. How are those enforced? → A: The test suite gets a second, small check for exactly those three things: one `@description` per component, a `@slot` annotation wherever the template renders the default slot, and no `{#` comment that runs past the end of its line. Without it, a component could pass the linter and still miss half of what Article XV asks for, which is the drift the issue wants CI to catch. Named slots and `@trigger` are left to review. Detecting a named slot from the template reliably is guesswork, and today `modal` is the only component another element opens.

### What "passes the gallery lint" means

**Ambiguous:** whether the rule is only the linter's exit status, or all of Article XV.

**Chosen:** two checks in the test suite. The first runs the gallery's linter and fails on errors and warnings, not hints. The second covers the parts of Article XV the linter does not read: exactly one `@description`, a `@slot` wherever the default slot is rendered, and no `{#` comment that spans lines. Every later component group meets both.

**Why:** the linter only compares `@prop` annotations with `<c-vars>`. A template with every prop documented and no description passes it, and so does one whose annotation wraps onto a second line and renders as page text. The issue asks that a component breaking "the documentation contract" fails CI. That contract is Article XV, so checking only what the linter checks would leave half of it unenforced. Named slots and `@trigger` are left to review: telling a named slot apart from any other undeclared variable is guesswork, and only `modal` needs a trigger today.

### Hints never fail

**Chosen:** hints pass, and no rule is silenced by configuration.

**Why:** Article XV says so directly. Some hints can't be avoided. `form.field` declares `help-text` and reads `help_text`, and the linter flags the underscore form as undeclared.

### D2 — The lint check reuses the gallery's scanner and linter functions

**Decision:** `tests/test_gallery_lint.py` discovers components with `django_cotton_gallery.core.catalog.scanner.scan` and lints them with `django_cotton_gallery.core.linter.lint_catalog`, rather than calling the `cotton_lint` command or walking the directory itself.

**Why:** calling the command would need the gallery installed as an app in the test settings, which prints its start-up notice into every run, and its output would have to be parsed back. A hand-written walk would restate the gallery's rule for naming `<dir>/index.html` components. The two functions are pure, need no settings, and lint exactly what `cotton_lint` lints.

**Revisit if:** a gallery release moves or renames either function. The pin is `>=1.0.0,<2`, so that arrives as a deliberate dependency bump.

**ADR:** none — a test-suite implementation choice, recorded here and in the test module.

## Annotating the components

From 002.

Clarifications, session 2026-09-26:

- Q: Does annotating a component change its attributes? → A: No. Annotations describe what each component declares on main today, including names that look internal, such as `avatar`'s `size_options` and `avatar.group`'s `space_options`. Renaming, removing or re-typing an attribute belongs to the feature for that component's group, and that feature updates the annotations as part of its own change.
- Q: How is the `form.field` error fixed? → A: The comment is reworded so it no longer names a component this package does not ship. The sentence pointed readers at a form-rendering component from another package, which Article XI also rules out. No lint rule is suppressed and no configuration is added to hide the finding.

### Annotate what exists, change nothing else

**Chosen:** annotations describe each component's attributes as they are on main, internal-looking ones included (`avatar`'s `size_options`, `avatar.group`'s `space_options`). No attribute is renamed, removed or re-typed.

**Why:** bringing each component in line with Article XIII is the job of its group's feature (FS-002 to FS-008). Changing attributes here would leave those features working against a moving target, and it would make this feature's diff a breaking change.

### `form.field`'s attribute-or-slot names

**Chosen:** `label`, `help-text` and `errors` are documented once, as `@prop`, and each description says a named slot of the same name also works. No separate `@slot:name` is added for them.

**Why:** they are declared in `<c-vars>`, so the linter requires a `@prop`. A second annotation under the same name would describe one input twice, and the gallery's reference doesn't say how it treats a prop and a slot that share a name.

### The `form.field` lint error

**Chosen:** reword the comment so it no longer mentions `<c-form.render>`.

**Why:** the linter reads the mention as a call to a component that doesn't exist. The sentence also pointed readers at a form-rendering component in another package, which Article XI rules out. Suppressing the rule would hide the same error in real markup later.

### D3 — "Rendered output unchanged" means equal after whitespace normalisation

**Decision:** FR-014 and SC-006 are checked by rendering every touched component before and after with the same attributes and comparing the output with runs of whitespace collapsed and both ends stripped, plus the existing tests passing unmodified. For `mockup.code.line`, whose content sits inside `<pre>`, the rendered `<pre …>…</pre>` must also be byte-identical.

**Why:** a `{# … #}` line renders nothing, but the newline after it still reaches the output, so a byte-for-byte comparison would report every annotated template as changed while the markup a browser builds is identical.

**Revisit if:** another component renders its content inside `<pre>` or anywhere else whitespace is visible.

**ADR:** none — how this feature verifies one requirement.

## The contributing guide

From 002.

Clarification, session 2026-09-26:

- Q: Where do the contributor docs live? → A: In a `CONTRIBUTING.md` at the repository root, linked from the README. It covers installing the development environment, running the gallery, running the linter directly, and how the same check runs in the test suite.

### Where the contributor docs go

**Chosen:** a new `CONTRIBUTING.md` at the repository root, linked from the README.

**Why:** the repository has no contributor guide. The README is written for adopters, and GitHub surfaces `CONTRIBUTING.md` to anyone opening an issue or pull request.

## The boundary between the demo and the lint work

From 002.

### Boundary with issue #10

**Chosen:** this feature does not touch the demo project. Making the demo the gallery alone and fixing gallery links that return 404 belong to #10.

**Why:** the linter reads the package's templates, not the demo's pages, so this feature needs nothing from #10 and can land in either order.

## Building and review

From 001.

### D3 Design review outcome

One verified high finding and three lower ones, all applied as plan edits: the theme switcher's partial is copied into every preview frame, so it holds only a script that builds the control in the interface page (T006, research). T002 asserts only what the server renders and leaves the browser behaviours to a check in the browser when the pull request is reviewed. T009 fails on an empty link collection. The two new test modules are declared as non-mirror tests (T007).

**ADR:** none — plan-level corrections local to this feature

From 002.

### D1 — Annotations land before the checks

**Decision:** the annotation stories (US3, US2, US4, US5, US6) are built first and the two suite checks (US7, US1) after them.

**Why:** both checks run over every template. Landed first, they would be red until the last template was annotated, and no story boundary before that could leave the suite green. Landed last, they arrive green, and each proves it can fail through its own tests against scratch templates. Until then the linter's own output is the proof for each annotation story.

**Revisit if:** a later feature adds a check that can be scoped per component from the start.

**ADR:** none — ordering inside this feature, nothing later inherits it.

### D4 — Design review applied

**Decision:** all four design-review findings were applied as plan and task edits: the lint check reads every report from one `lint_catalog` call, the annotation stories prove the three rules the annotation check will later enforce, both new test modules are registered in one task, and the render comparison strips both ends and holds `mockup.code.line`'s `<pre>` byte-identical.

**Why:** none needed a spec change, and each was a sentence in `plan.md` or `tasks.md`.

**ADR:** none — review record for this feature.

### D5 — Discovery checks grouped into classes

**Decision:** the two "catalog is not empty" tests written in US7 and US1 were moved into `TestPackageTemplates` and `TestPackageCatalog` while finishing the build, rather than reopening those stories.

**Why:** the test-structure check requires every test to sit in a `Test<Subject>` class. The fix is a two-line move with no change to what either test asserts.

**ADR:** none — a structural correction inside this feature.

### D6 — The review fix changed one of this feature's own scratch tests

**Decision:** the scratch test for a passing default slot now uses `{# @slot — The body. #}` instead of `{# @slot The body. #}`.

**Why:** the review showed the gallery reads no description from the second form: it takes the text as sample content. The slot rule now requires a description, so that input is meant to fail, and a new test asserts that it does. The test was written earlier in this feature and never ran on main.

**ADR:** none — a correction inside this feature.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### The folder-component links

- **Every sidebar link opens its component, and nothing is skipped** (001's Clarifications on the 404, "The folder-component 404 is a gallery defect", D2, US2 scenarios 2 and 3, FR-008, FR-009, SC-003, and research "The index-file defect"). The locked django-cotton-gallery is 1.1.0 (pull request #197), and its path resolver (`core/catalog/resolver.py`) now falls back to `<name>/index.html`. `tests/test_gallery_links.py::TestGallerySidebarLinks::test_sidebar_link_opens_its_component` passes for every link, folder components included.
- **The skip is still in the test, and the dependency's minimum was not raised.** The test still skips a folder component when its link returns 404, naming issue #96 (`FOLDER_COMPONENT_ISSUE`, `is_folder_component`). Issue #96 was closed as not planned on 2026-10-08, before the gallery fixed the defect, by which time seventeen links were affected, not six. `pyproject.toml` still allows `django-cotton-gallery>=1.0.0,<2`, so an environment resolving an older gallery would skip those links again without failing.

### Test settings and the start-up notice

- **The test settings do not borrow the demo's app list** (001's research "Test settings"). `tests/settings.py` declares its own `INSTALLED_APPS`, the gallery included, and uses the demo's URLconf (`ROOT_URLCONF = "demo.urls"`). Nothing is imported from `demo/settings.py`.
- **The gallery is installed in the test settings, and its start-up notice is silenced by a warning filter** (002's research "The start-up notice", which says `tests/settings.py` removes the app). `tests/settings.py` installs `django_cotton_gallery` for the sidebar-link test, and `pyproject.toml`'s `filterwarnings` ignores the gallery's "MOUNTED AND SERVING" warning. The lint check still imports only the gallery's pure modules (002's D2 holds).

### The preview assets

- **The previews load Cally and an icon font as well** (001's research "How the gallery takes a project's assets", "CDN pins" and D1, which name daisyUI, Tailwind's browser build and Alpine). `demo/templates/django_cotton_gallery/_extra_head.html` also loads Cally 0.9.2 as a module from unpkg, pinned to an exact version, for the calendar (FS-007; `tests/test_specialised_inputs.py::TestDemoHeadLoadsCally`), and the Bootstrap Icons 1 font from jsDelivr, so a class such as `bi bi-house` typed into an icon attribute renders a glyph (pull request #100; `tests/test_demo.py::TestPreviewAssetsScopedToRawPage::test_raw_page_includes_the_head_partial_script`). Alpine's URL names its browser build, `alpinejs@3/dist/cdn.min.js` (008's D7).

### The lint check

- **One linter finding is ignored** (002's Clarification on which findings fail, the edge case "none is suppressed by configuration", and "Hints never fail": "no rule is silenced"). django-cotton-gallery reads `class:merge="…"` in `<c-vars>` as a prop named `merge` and reports it as undocumented. `GalleryLint.is_merge_misread` in `tests/test_gallery_lint.py` drops exactly that `missing-annotation` finding, and every other finding still fails (https://github.com/django-mvp/daisy-cotton/issues/177). It is a filter in the test, not configuration. 1.1.0 still reports it, on 72 components.
- **`cotton_lint --warnings-as-errors` run by hand does not pass** (002's SC-001, and Article XV's checklist line). For the same reason it reports 72 warnings and exits 1. `CONTRIBUTING.md` says so: a finished component reports no errors or warnings "apart from the `merge` warning".
- **A hyphenated tag inside another component's gallery example is written with an underscore** (not in 001 or 002). The gallery's linter does not read a hyphen as an underscore when it builds its list of known tags, so `<c-hover-gallery>` used inside another template is reported as `unknown-component`. Gallery examples write `<c-hover_gallery>`, which renders the same (https://github.com/django-mvp/daisy-cotton/issues/107, still reported by 1.1.0).

### The annotation check

- **The annotation check makes four checks, not three** (002's Clarification on what the linter does not check, US7, FR-015 to FR-017, and "What 'passes the gallery lint' means"). `AnnotationRules.choice_problems` in `tests/test_gallery_annotations.py` also requires every `variant`, `align`, `position` and `placement` prop to be typed `select['…']` listing its values, so the gallery offers a choice instead of a text box (pull request #100, Article XV). `AnnotationRules.slot_problems` also requires the default `@slot` to carry a description the gallery reads, as 002's D6 records.

### The components annotated

- **`form.field` no longer exists** (002's US3, FR-007, FR-008, the Clarifications on the form field, "`form.field`'s attribute-or-slot names" and "The `form.field` lint error"). It was removed; a field is built from a fieldset, a label and a control (FS-007; `tests/test_form_field_removed.py`).
- **The package has 83 components, not 21** (002's research "Baseline", SC-001, SC-004 and the assumption on the component set). The two checks discover every template, so each one added later was covered without a change to either test. `avatar`'s `size_options` and `avatar.group`'s `space_options` (002's Clarification on annotating, "Annotate what exists", US5 scenario 3) were later removed by the avatar's own work (FS-005).

### The demo

- **The demo routes the gallery only with `DEBUG` on** (not in 001). `demo/urls.py` includes the gallery's URLs only when `settings.DEBUG` is set, because the gallery serves component source.
- **The root URL redirects to `/django-cotton-gallery/`** (001's FR-001, SC-005). Every gallery route carries that prefix, so the demo's root is a redirect named `home` to `django_cotton_gallery:index`, which SC-005's "one redirect" allows (https://github.com/django-mvp/daisy-cotton/issues/98).

### Browser checks

- **No test runs a browser** (001's D3, and US1 scenarios 2, 3 and 6). `tests/test_demo.py` asserts only what the server renders. Its docstring and pull request #95 leave theme switching, the theme persisting across pages, the previews' assets staying out of the interface page and alert dismissal to a check in the browser when the pull request was reviewed, and no result of that check is recorded. While the demo was built, a browser script that was not committed ran once: it found the theme picker on the interface page and none of the preview assets loaded there, the raw page and the preview frames carrying them and defaulting to light, and a theme change reaching every frame, stored, and kept on another component's page. It did not notice that daisyUI was loaded through `<script>` tags the browser refuses, which was found by reading the head partial when the stories were accepted (D4). Alert dismissal was not checked then, and it did not work in the gallery until the feedback components' browser check found that Alpine's URL loaded a build a browser cannot run (008's D7, pull request #110).
