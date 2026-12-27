# FS-009 research

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/research.md (all of it: how the gallery takes a project's assets, theme switching across frames, the index-file defect, test settings, CDN pins)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/002-gallery-lint/research.md (all of it: the opening, linter entry points, the start-up notice, named slots and hints, CI, baseline)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/010-specialised-inputs/research.md (R3, its last paragraph only: the demo loads Cally into the previews; the rest of R3 is in FS-007's research)

Each section below keeps its own numbers. A D-, FR-, SC- or US-number belongs to the old specification named in the section's "From" line: 001 (the gallery demo, written for issue #10) and 002 (the gallery annotations and linter, written for issue #11), which are both now FS-009, 008 (the feedback components, issue #17), now FS-006, and 010 (the specialised inputs, issue #19), now FS-007. "US4, scenario 4" in a section from 002 is 002's user story 4. A T-number names a task in that old specification's task list. A file the text names on its own (`spec.md`, `decisions.md`, `plan.md`) belonged to that old specification's folder. Where the text names another old specification by number it means that old file. An "Article" is an article of `CONSTITUTION.md`. Issue and pull request numbers are this repository's. "Main" means the main branch as it stood when the text was written, and versions are the ones installed then: the gallery locked now is django-cotton-gallery 1.1.0. What the code does now, where it differs, is in [decisions.md](decisions.md), "Where the code differs".

## The preview assets

From 001.

### How the gallery takes a project's assets

django-cotton-gallery 1.x offers two extension points and uses both in its interface page (`base.html`), in the preview iframe it builds from a `<template id="cg-frame-head">` copy of the same content (`isolated-stage.js`, same-origin `srcdoc`), and in the standalone `raw/` page:

- `DJANGO_COTTON_GALLERY_EXTRA_CSS` / `_EXTRA_JS`: URL lists.
- `django_cotton_gallery/_extra_head.html` and `_extra_body.html`: partials, included when a project supplies them.

**Decision**: supply the two partials from the demo app, and set neither URL list.

**Why**: the URL lists load into the gallery's interface page as well as the previews, and daisyUI's base styles would restyle the gallery's own chrome. A script in `_extra_head.html` can tell a preview document (inside the iframe, or a `raw/`, `preview/` or `thumb/` page) from the interface page and load daisyUI, Tailwind's browser build and Alpine into previews only.

### CDN pins

daisyUI 5 (`daisyui@5` and `daisyui@5/themes.css`), Tailwind's browser build 4 (`@tailwindcss/browser@4`) and Alpine 3 (`alpinejs@3`), each from jsDelivr and pinned to a major version. The demo is a development target. A minor release changing a preview is visible immediately and costs nothing.

From 010.

The demo loads Cally in the preview documents from `https://unpkg.com/cally@0.9.2` as a module, beside daisyUI, Tailwind and Alpine in `demo/templates/django_cotton_gallery/_extra_head.html`. The package loads nothing (spec FR-018).

## The theme switcher

From 001.

### Theme switching across frames

The preview iframe is same-origin, so the interface page can reach `frame.contentDocument` and a `storage` event reaches it too.

**Decision**: `_extra_head.html` sets `data-theme` on a preview document from `localStorage` before first paint. `_extra_body.html` holds only a script, because the gallery copies it into every preview frame and the raw page too. The script builds a `<select>` of the ten themes when it runs in the interface page and does nothing elsewhere. A change stores the choice and sets `data-theme` on every iframe document on the page. Frames created later read the stored value when they load.

**Rejected**: a query-string theme. The gallery rebuilds its URLs and would drop it between pages.

## The folder-component links

From 001.

### The index-file defect

Recorded in `decisions.md`. The sidebar lists `card/index.html` as `card` and links to `/django-cotton-gallery/card/`, and the detail view resolves only `card.html`. Six links return 404 today. The test reads the links from the rendered index page, so it follows whatever the sidebar lists.

**Tracking**: an issue in this repository, filed during implementation. Nothing is filed with the gallery project.

## Test settings and the gallery's start-up notice

From 001.

### Test settings

The test settings imported the demo's django-mvp configuration and removed the gallery from `INSTALLED_APPS` to keep its startup notice out of test output. The sidebar-link test needs the gallery installed and routed.

**Decision**: test settings keep borrowing the demo's app list, gallery included, and the gallery's startup notice is accepted in test output unless it turns out to be noisy, in which case it is silenced in the test settings rather than by removing the app.

From 002.

### The start-up notice

`DjangoCottonGalleryConfig.ready()` warns when the gallery's URLs are mounted. It runs only when `django_cotton_gallery` is in `INSTALLED_APPS`. `tests/settings.py` already removes it for that reason, and importing `core.linter` or `core.catalog.scanner` does not load the app.

## Running the gallery's linter in the test suite

From 002.

What the plan rests on, read from django-cotton-gallery 1.0.0 as installed and from the repository on main (`cc7473f`).

### Linter entry points

- `python manage.py cotton_lint` builds the catalog through the gallery's settings, calls `lint_catalog(catalog.sources())`, prints each finding and exits 1 on any error, or on any warning with `--warnings-as-errors`.
- `django_cotton_gallery.core.linter.lint_catalog(pairs)` is the pure function underneath. It takes `(component_path, source)` pairs, builds the set of known component tags from those paths (so `unknown-component` is judged against the catalog it is given), and returns a `LintReport` whose `ComponentReport`s expose `errors`, `warnings` and `hints`. Its module docstring calls it the public API and says it has no I/O and no Django imports.
- `django_cotton_gallery.core.catalog.scanner.scan(CatalogConfig(cotton_dir=...))` is the gallery's discovery walk. It maps `<dir>/index.html` to the component `<dir>`, skips `_`-prefixed files, and fills each `Component` with its `path` and `source`.

**Conclusion:** the suite can lint exactly what `cotton_lint` lints by calling `scan` and `lint_catalog` directly, with no gallery settings and no installed app.

### Named slots and hints

`scan_undeclared_template_vars` adds every `{# @slot:name #}` in the source to the allowed names, so annotating `card`'s `actions` removes the `undeclared-template-var` hint for it (spec US4, scenario 4).

### CI

The shared test workflow runs `uv sync --locked` and then `uv run pytest` for every Python and Django pair in the matrix. `uv sync` installs the default `dev` group, which carries the gallery, so a pytest check runs in every test job with no workflow change (FR-005).

### Baseline

`uv run python manage.py cotton_lint --warnings-as-errors` on main: `3/21 clean · 1 errors · 88 warnings`, exit 1. The error is `unknown-component` for `<c-form.render>` inside `form/field.html`'s `{% comment %}` block. No template has a `{#` that runs past its line.

18 of the 21 templates render `{{ slot }}`. The three that do not are `icon`, `avatar` and `dock.item`, so they need no default `@slot`. The annotation check derives this from each template, not from a list.
