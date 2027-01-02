# FS-009: The component gallery

**Serves**: G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template)

Every component documents itself for django-cotton-gallery, and the repository's demo project is that gallery and nothing else. A developer opens a component's gallery page and learns its attributes, their types, defaults and choices, and its slots, all read from one-line annotations at the top of its template, then tries it in a live preview under any of ten daisyUI themes. A contributor starts the demo, lands in the gallery and reaches every component from its sidebar. The previews load daisyUI, Tailwind's browser build, Alpine, Cally and an icon font, so a component that needs a script or an icon behaves there as it would in a host project, while the package itself still ships none of them. The test suite keeps the documentation from drifting: it runs the gallery's linter over every component and fails on any error or warning, and it adds the checks the linter does not make. A contributing guide says how to run all of it. The gallery is a development tool: it is a development dependency, the demo routes it only with `DEBUG` on, and nothing in the package needs it at runtime.

## User stories

### US-1 — A contributor starts the demo and lands in the component gallery — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a checkout with its development dependencies installed, **When** a contributor opens the demo's root URL, **Then** they are redirected to the gallery's index, and the demo serves no page of its own.
2. **Given** the demo's settings, **When** they are read, **Then** they install Django, Cotton, the gallery and the development toolchain's live reload, and no other package that supplies components, menus, icons or forms.
3. **Given** the test settings, **When** the suite runs, **Then** the gallery is installed and reached through the demo's URLs, and no other package is needed.
4. **Given** the demo running with `DEBUG` off, **When** a gallery URL or the root URL is requested, **Then** it is not routed, because the gallery serves component source and the root URL only leads to it.

### US-2 — A contributor picks the theme every preview renders in — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** the gallery's interface page, **When** it loads, **Then** a theme picker in its top-right corner offers light, dark, cupcake, emerald, corporate, synthwave, dracula, business, night and winter.
2. **Given** a preview on the page, **When** the contributor picks another theme, **Then** every preview on the page re-renders in that theme's semantic palette.
3. **Given** a theme picked on one gallery page, **When** the contributor opens another component, **Then** its preview opens in the same theme, with no flash of the default theme first.
4. **Given** no theme picked yet, or the browser's storage disabled, **When** a preview loads, **Then** it uses light.
5. **Given** a preview frame or a raw page, **When** it loads, **Then** no theme picker is drawn inside it.

### US-3 — A contributor opens every component from the gallery sidebar — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** the gallery sidebar, **When** every component link in it is opened, **Then** each returns its component's page, titled with the component's name.
2. **Given** a component whose template is a folder (`card/index.html`, `mockup/code/index.html`), **When** its link is opened, **Then** it returns that component's page.
3. **Given** a component added later, a single file or a folder, **When** the suite runs, **Then** its link is checked with no change to the test.
4. **Given** a sidebar that rendered no component links, **When** the suite runs, **Then** the check fails rather than passing with no cases.

### US-4 — A contributor tries a component's behaviour in its preview — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** any preview or raw page, **When** it loads, **Then** it carries daisyUI and its themes as stylesheets, Tailwind's browser build, Alpine's browser build, Cally as a module at a pinned version, and the Bootstrap Icons font.
2. **Given** the gallery's own interface page, **When** it loads, **Then** none of those is loaded into it, so daisyUI does not restyle the gallery.
3. **Given** `alert` with `dismissible` set in its preview, **When** the contributor clicks the dismiss button, **Then** the alert disappears.
4. **Given** an icon attribute in a preview's controls, **When** the contributor types a class such as `bi bi-house`, **Then** a glyph renders.
5. **Given** the demo's settings, **When** they are read, **Then** neither of the gallery's settings for extra CSS and JavaScript URLs is set.

### US-5 — A developer learns a component from its gallery page without opening its template — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** any component's gallery page, **When** a developer reads it, **Then** it carries one description of what the component is for, and for a parent and child such as `dock` and `dock.item`, how each relates to the other.
2. **Given** any name a component declares in `<c-vars>`, **When** its annotation is read, **Then** it has a type, a default equal to the `<c-vars>` value or `required`, and a description, under the name a caller writes (`pin-rows`, not `pin_rows`).
3. **Given** a prop that takes one of a fixed set of values (`variant`, `align`, `position`, `placement`), **When** the gallery shows it, **Then** it offers those values as a choice, not a text box.
4. **Given** a component that renders its default slot, **When** its page is read, **Then** a slot annotation describes what goes there, and every named slot a caller can fill, including one the component only forwards to another component, has its own.
5. **Given** a component another element opens (`modal`, `drawer`), **When** its page is read, **Then** a trigger annotation shows the markup that opens it.
6. **Given** any component, **When** it renders, **Then** no annotation text appears in the page.

### US-6 — A contributor's change fails the suite when a component breaks the gallery's linter — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** every component lint-clean, **When** the test suite runs, **Then** the lint check passes.
2. **Given** a component that declares a `<c-vars>` name with no `@prop`, **When** the suite runs, **Then** it fails, and the failure reads `<component> L<line> <rule>: <message>`.
3. **Given** a component that calls a Cotton component the package does not have, **When** the suite runs, **Then** it fails on that error.
4. **Given** a component whose only findings are hints, **When** the suite runs, **Then** the check passes.
5. **Given** a new template under the package's `cotton/` directory, **When** the suite runs, **Then** it is linted with no change to the test.
6. **Given** the gallery reporting a `class:merge` declaration as an undocumented prop named `merge`, **When** the suite runs, **Then** that one finding is ignored and every other finding still fails.
7. **Given** a pull request, **When** CI runs the test jobs on every supported Python and Django pair, **Then** the lint check runs in each.

### US-7 — A contributor's change fails the suite when a component misses documentation the linter does not check — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a component with no `@description`, or with two, **When** the suite runs, **Then** it fails and names the component.
2. **Given** a component that renders `{{ slot }}` with no default `@slot`, or with one the gallery reads no description from (`{# @slot The body. #}`), **When** the suite runs, **Then** it fails and names the component.
3. **Given** a `{#` that does not close with `#}` on the same line, **When** the suite runs, **Then** it fails and names the component and the line.
4. **Given** a `variant`, `align`, `position` or `placement` prop typed `text`, or a `select` that lists no values, **When** the suite runs, **Then** it fails and names the prop.
5. **Given** a component that renders no default slot, or names `{{ slot }}` only inside a comment, **When** the suite runs, **Then** no default `@slot` is required.

### US-8 — A contributor learns from the contributing guide how to run the gallery and the checks — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** the README, **When** a contributor looks for how to contribute, **Then** it links to `CONTRIBUTING.md`.
2. **Given** `CONTRIBUTING.md`, **When** a contributor follows it, **Then** it gives the commands to install the development environment, start the gallery, run the linter, run the test suite and run the other checks, and the address the gallery opens at.
3. **Given** `CONTRIBUTING.md`, **When** a contributor reads about the linter, **Then** it says errors and warnings fail and hints do not, names the expected `merge` warning, lists the checks the suite adds, and links to the gallery's annotation reference.
4. **Given** `CONTRIBUTING.md`, **When** a contributor reads about adding a component, **Then** it says a component is not done until it carries its annotations and the suite passes, and that a new template is picked up with no list to edit.

## Behaviour

### The demo

- The `demo/` project is a development target, never deployed. Its root URL is a redirect named `home` to `django_cotton_gallery:index`, at `/django-cotton-gallery/`, because every route the gallery defines carries that prefix (https://github.com/django-mvp/daisy-cotton/issues/98). The demo has no other page and supplies no error pages of its own.
- `demo/urls.py` includes the gallery's URLs and the `home` redirect only when `DEBUG` is on. `demo/settings.py` sets it, lists `daisy_cotton` above `demo` in `INSTALLED_APPS` so the gallery indexes the package's components, and installs `django_browser_reload` from the shared development toolchain for live reload.
- The demo installs no package that supplies components, menus, icons or forms. Making the package name no host project, in its documents, demo and tests, is FS-001's.
- The test settings (`tests/settings.py`) install the gallery and use the demo's URLconf, so the suite reaches the gallery's pages. The gallery's start-up notice is silenced by a warning filter in `pyproject.toml`.

### The previews

- django-cotton-gallery loads a project's `django_cotton_gallery/_extra_head.html` as the head of every preview and raw document, and copies `_extra_body.html` into every document, its interface page included. The demo supplies both and sets neither `DJANGO_COTTON_GALLERY_EXTRA_CSS` nor `DJANGO_COTTON_GALLERY_EXTRA_JS`, since those load into the interface page as well.
- The head partial's script runs only in a preview document (inside a frame, or a `raw/`, `preview/` or `thumb/` page). It loads daisyUI 5 and its themes as `<link rel="stylesheet">` from jsDelivr, Tailwind's browser build 4, Alpine 3's browser build (`alpinejs@3/dist/cdn.min.js`), Cally 0.9.2 as a module from unpkg and the Bootstrap Icons 1 font, then sets `data-theme` from the stored choice before first paint.
- Alpine is there so the alert's dismiss button works in its preview (FS-006), Cally so the calendar's does (FS-007), and the icon font so an icon attribute can be tried by typing a class. The package itself loads none of them.
- With JavaScript off in the browser, the previews, the theme picker and alert dismissal stop working, which is acceptable for a development tool.

### The theme picker

- The body partial holds only a script. It builds a `<select>` labelled "Theme" only in the interface page, pinned with inline styles to the top-right corner, since that page carries none of daisyUI's classes.
- It offers ten themes: light, dark, cupcake, emerald, corporate, synthwave, dracula, business, night and winter. A choice is stored in `localStorage` under `daisy-cotton-theme` and set as `data-theme` on every frame on the page, and a frame that loads later takes it too. Light is the default, and the default when storage is disabled.

### The sidebar links

- Every component link the sidebar renders opens its component's page, including a component whose template is `<name>/index.html`. django-cotton-gallery 1.1.0 resolves both forms. A component with both `name.html` and `name/index.html` is listed from `name.html`, in Cotton's resolution order; none exists today.
- `tests/test_gallery_links.py` collects the links from the rendered index page, so a component added later is covered, and it fails if there are none.

### What every component's annotations carry

- At the top of its template, as single-line Django comments in the format of the gallery's annotation reference: one `@description`; one `@prop` for every name declared in `<c-vars>`, with a type, a default matching `<c-vars>` (or `required`) and a description, under the name a caller writes; a prop with a fixed set of values typed `select['…']` listing them; one `@slot` for the default slot and one `@slot:name` for every named slot a caller can fill, each with a description; and `@trigger` on a component another element opens. This is Article XV of `CONSTITUTION.md`, and section 2 of `docs/contributing/standards/code-documentation.md`.
- Explanations too long for an annotation go in a `{% comment %}` block. A component meant for running text keeps its annotations inside one such block (FS-001).
- Each component family spec says what its own entries show: FS-002 to FS-008.

### The lint check

- `tests/test_gallery_lint.py` discovers the package's `cotton/` directory with the gallery's own scanner and lints it as one catalog with `lint_catalog`, the functions `cotton_lint` runs, importing only the gallery's pure modules (`GalleryLint`).
- Errors and warnings fail; hints never do, and no rule is turned off by configuration. The one exception is the gallery's report of `class:merge` as an undocumented prop named `merge`, which `GalleryLint.is_merge_misread` ignores until a gallery release understands it (https://github.com/django-mvp/daisy-cotton/issues/177). Run by hand, `cotton_lint --warnings-as-errors` reports those warnings and exits 1.
- A hyphenated tag used inside another component's gallery example is written with an underscore (`<c-hover_gallery>`), because the gallery's linter does not count the hyphenated spelling as a known tag; both render the same (https://github.com/django-mvp/daisy-cotton/issues/107).
- The shared test workflow installs the development group, which carries the gallery, and runs the suite on every Python and Django pair, so the check runs in each job.

### The annotation check

- `tests/test_gallery_annotations.py` reads each template's source (`AnnotationRules`) and fails on: a count of `@description` other than one; `{{ slot }}` rendered outside a comment with no default `@slot`, or with one the gallery reads no description from; a `variant`, `align`, `position` or `placement` prop not typed `select` with its values; a `{#` not closed on its own line. Named slots and `@trigger` are left to review.

### The contributing guide

- `CONTRIBUTING.md`, linked from the README's *Contributing* section, covers setting up with uv, opening the gallery, running `cotton_lint`, the suite and the pre-commit checks, what fails, what a finished component needs, and recording a change.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **The demo is the gallery alone, on a plain Cotton and daisyUI page.** Alpine and Cally are scripts, not host packages, so the previews load them.
- **Preview assets come from the gallery's head partial, scoped to previews**, never from its URL-list settings, which would restyle the gallery's own interface.
- **daisyUI loads as stylesheets.** jsDelivr serves it as `text/css` with `nosniff`, so a `<script>` tag for it is refused.
- **Folder components keep their layout.** The gallery's 404 on them was a defect in the gallery, so no template was moved and no gallery view overridden; the test skipped those links until a release fixed it.
- **Two checks in the suite**: the gallery's linter, failing on errors and warnings, and a small check for what the linter cannot see.
- **The lint check calls the gallery's scanner and linter functions**, not the `cotton_lint` command, so it needs no gallery settings and parses no output.
- **Annotations describe what a component declares; they change nothing about it.** Changing attributes belongs to each component's own work.
- **The contributor guide is `CONTRIBUTING.md`**, which GitHub shows to anyone opening an issue or pull request.

## Out of scope

- The components and what each one's gallery entry shows: FS-002 to FS-008. The conventions every component follows, `<c-icon>`, and the package naming no host project: FS-001.
- The alert's dismiss behaviour and the README's note that it needs Alpine: FS-006. The calendar and the README's note on loading Cally: FS-007.
- Listing and documenting components from the command line or from Python: FS-010.
- A test for named slots and `@trigger`: excluded. Telling a named slot from any other undeclared variable is guesswork, so review checks them.
- Gallery features django-cotton-gallery does not provide, serving the gallery at the root URL without a redirect (https://github.com/django-mvp/daisy-cotton/issues/98), and custom error pages: excluded.
- Deploying the demo: excluded. It is never deployed.

## Code

- `demo/settings.py` (`INSTALLED_APPS`, `DEBUG`), `demo/urls.py` (`home`, the `django_cotton_gallery.urls` include under `DEBUG`)
- `demo/templates/django_cotton_gallery/_extra_head.html`, `demo/templates/django_cotton_gallery/_extra_body.html`
- `tests/settings.py`; `pyproject.toml` (`django-cotton-gallery` in the `dev` group, the gallery's warning in `filterwarnings`)
- The annotations at the top of every template under `daisy_cotton/templates/cotton/`
- Tests: `tests/test_demo.py`, `tests/test_gallery_links.py`, `tests/test_gallery_lint.py` (`GalleryLint`), `tests/test_gallery_annotations.py` (`AnnotationRules`), `tests/test_specialised_inputs.py` (`TestDemoHeadLoadsCally`)
- Docs: `CONTRIBUTING.md`, `README.md` (*Contributing*), `CONSTITUTION.md` (Article XV), `docs/contributing/standards/code-documentation.md` (section 2), `CONTEXT.md` (*Demo*), `CHANGELOG.md` (v0.1.0), `docs/ROADMAP.md` (R1)
