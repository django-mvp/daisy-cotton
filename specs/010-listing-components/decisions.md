# FS-010 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/011-component-listing/decisions.md (all of it: the opening and D1 to D14)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/011-component-listing/spec.md (its Clarifications, session 2026-11-26, every question and answer)

Each section below keeps its own numbers. A D-, FR-, SC- or US-number, a clarification ("Clarification Q1") and a code such as DR-001, COR-001 or TST-001 belong to old specification 011 (listing the Cotton components a project can use, written for issue #171), now FS-010: a DR-, COR- or TST-code names a finding of the review the decision records. "US1 scenario 8" is 011's user story 1, scenario 8. A file the text names on its own (`spec.md`, `plan.md`) belonged to 011's folder, and "the plan" is 011's `plan.md`. An "Article" is an article of `CONSTITUTION.md`. Issue numbers are this repository's. "Main" means the main branch as it stood when the text was written, and versions are the ones installed then: django-cotton 2.10.0 and django-cotton-gallery 1.1.0 are locked now. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 011.

Choices made while writing the spec, with the reasoning too long for *Clarifications* in `spec.md`.

The clarifications, session 2026-11-26, are each placed under their topic below, in the words the spec recorded them in.

## Where the command lives and what it depends on

From 011.

### D1: The command lives in daisy-cotton

daisy-cotton is the package every project built on these components already installs, including projects that use none of django-mvp. Putting the command here means it is available in all of them, and in daisy-cotton's own demo. The README's *Scope & philosophy* is widened by exactly this one item, and says so.

**ADR:** none — where one command lives; the README's scope section already records the exception

### D2: No new runtime dependency

Article XI limits the package's runtime dependencies to Django and django-cotton. django-cotton-gallery owns the annotation syntax and has a parser for it (MIT licence, no Django imports in its parser), but it also ships views, URLs and templates, and today it is a development dependency only, used by the demo. The command therefore cannot import it at runtime. Reading the annotations in the gallery's syntax is the requirement (FR-013); how that is done is for the plan, with these constraints: copying the gallery's code keeps its MIT notice, and SC-002 checks the result against the gallery's own parser in the test suite, where the gallery is installed.

**ADR:** docs/adr/0002-annotation-parser-is-a-copy.md

### D10: The catalog is documented as a Python API

The repository's documentation check requires every new public name to be quoted on a page. `Component` and `ComponentCatalog` are useful from Python as well as through the command, so the README documents them in one paragraph, and `catalog.py` declares `__all__` as those two and `ComponentNotFound`. The copied parser is exempt from that check in `pyproject.toml`, because its names are the gallery's, not this package's.

**ADR:** none — local to this feature

## Which components are found, and their names

From 011.

Clarifications, session 2026-11-26:

- Q: Which components does the command list? → A: Every component the project can render with a `<c-…>` tag: those in the project's own template folders and those in every installed app's `templates/` folder, under the project's `COTTON_DIR` (default `cotton`). It finds them the way django-cotton does when a page renders, so the list never shows a component the project cannot use, or misses one it can.
- Q: What name does each component get? → A: The name used in its tag: folders become dots (`cotton/card/title.html` is `card.title`), and `<folder>/index.html` is the component named after the folder (`cotton/card/index.html` is `card`). A file that sits beside a folder of the same name wins over the folder's `index.html`, as it does in django-cotton.
- Q: What happens when two template folders provide a component with the same name? → A: It is listed once, under the copy that renders, which is the first one Django's template loaders find. Its line notes that it overrides another package's copy, and `--show` names the package it overrides.
- Q: What does "the package it comes from" mean? → A: The installed app whose `templates/` folder holds the file, by its app label. A file in a project-level template folder (`TEMPLATES` `DIRS`) is shown as `project`.
- Q: Which files are skipped? → A: Any file in a folder, or with a name, that starts with `_`, the convention the component gallery uses for private partials. Only `.html` files are components.

### D3: Overrides follow the template loaders, not the list of installed apps

A project's own template folder usually overrides a package's component, and between apps the first one in `INSTALLED_APPS` wins. Both follow from Django asking its template loaders in order and taking the first file found. The command follows the same order rather than reproducing either rule, so it agrees with what a page renders (SC-004). django-cotton's own loader also searches `BASE_DIR/templates` when that folder exists, even if `TEMPLATES` `DIRS` does not name it, so the command covers that folder too.

**ADR:** none — follows from how Django's loaders already work, nothing new for later work to abide by

### D12: The catalog follows django-cotton's fallback to `cotton/`

django-cotton 2.9 renders a component from the default layout (`cotton/`, snake-cased file names) when the configured `COTTON_DIR` or hyphenated name finds no file. Earlier versions do not. The catalog follows whichever version is installed, by using django-cotton's own list of candidate paths when it has one, so the list keeps agreeing with what a page renders (Clarification Q1, SC-004). US1 scenario 8, the snake-cased edge case, FR-002 and FR-011 were corrected to say so. The runtime floor stays at django-cotton 2.6.

**ADR:** none — a behaviour of this command that follows the installed django-cotton

### D14: Names are shown as a tag writes them

With `COTTON_SNAKE_CASED_NAMES` on, the default, a component's name and tag use hyphens where its file name has underscores: `radial_progress.html` is listed as `<c-radial-progress>`. Showing the file's spelling would lead a reader, or an agent, to copy a form the project does not write. With the setting off, the file's spelling is the tag. FR-003 was corrected to say so, and the tests that expected the file's spelling (`only_project`, `profile_card`, `hover_gallery`, `only_here`, and the comparison with the gallery's names) now expect the hyphenated one. Lookups accept either spelling, as before.

**ADR:** none — a behaviour of this command, recorded in its spec

## The list

From 011.

Clarifications, session 2026-11-26:

- Q: How does the search term match? → A: Anywhere in the component's name, ignoring case. `card` matches `card`, `card.title`, `mvp.card` and `profile_card`. Hyphens and underscores in the term and the name are treated as the same character, because django-cotton treats `<c-hover-gallery>` and `<c-hover_gallery>` as the same component by default.
- Q: Can a developer search descriptions? → A: Yes, with `--text <words>`, which keeps components whose description contains the words, ignoring case. It combines with the name term: both must match.
- Q: Can the list be limited to one package? → A: Yes, with `--package <label>`, which combines with the other filters.
- Q: How long is a description in the list? → A: Its first sentence. A description is often several sentences, and the list is meant to be scanned. The full description appears under `--show`.
- Q: What does the list show for a component with no `@description`? → A: An em dash in place of the description. It is still listed.
- Q: Is there machine-readable output? → A: Yes. `--json` prints the same information as JSON, for the list and for `--show`. In JSON, `--show` also gives the paths of the templates that use the component, not only the count.
- Q: What does the bare command print in a project with many components? → A: Every component, one line each, followed by a count. A django-mvp project has about 190 components, which is short enough to read once. The search and filters exist to shorten it.

## One component's documentation

From 011.

Clarifications, session 2026-11-26:

- Q: What does "how many templates use it" count? → A: The template files, in every folder the project loads templates from, that reference the component by its tag (`<c-card.title`) or by the `{% cotton card.title %}` tag. Templates inside a `COTTON_DIR` folder are not counted: they are components themselves, and one component using another says nothing about which component the project's pages have settled on. The full documentation prints the count. A dynamic reference (`<c-component is="…">`) names the component only at render time, so it is not counted, and the documentation says the count excludes dynamic references.
- Q: What does `--show` do with a name that matches nothing? → A: It exits with an error that names the term and lists up to five components with the closest names, so the next attempt can be exact.

### D4: Usage counts page templates, not components

"How many templates use it" is counted across every folder the project loads templates from, including installed packages, but never inside a `COTTON_DIR` folder. A component used inside another component is a building block of that component, not a choice a page made, so counting it would make a near-copy look settled on. The JSON output gives the paths of the templates it counted.

**ADR:** none — a behaviour of this command, recorded in its spec

### D5: A name that matches nothing suggests the closest names

`--show` exists for a name the developer already believes is right, so a miss is usually a typo or a wrong folder. Listing the closest names (`card.title` for `card.titel`) gets the next attempt right, where an error alone costs a full list.

**ADR:** none — a behaviour of this command, recorded in its spec

### D6: Hidden props are shown

The gallery's `hidden` marker hides a prop from the gallery's interactive controls. A developer reading the documentation still needs to know the prop exists, so it is shown and marked hidden.

**ADR:** none — a behaviour of this command, recorded in its spec

### D9: A prop with a default is never required

The copied parser drops `required` on a prop that also has a `default`, since a default means the prop never has to be given. The command shows what the parser reads, so such a prop is not listed as required. The copy stays unchanged (D2).

**ADR:** none — covered by docs/adr/0002-annotation-parser-is-a-copy.md

## Building and review

From 011.

### D7: Housekeeping on this branch

Three repairs that main needed before the build could start green, to match standards it already had: `ruff-base.toml` re-copied from the shared templates (with the repo's own carve-outs moved to `extend-per-file-ignores`, which merges rather than replaces), `docs/brainstorm.md` moved to `docs/developer/`, and the documentation standard added under `docs/contributing/standards/` with a pointer from Article VI. None changes behaviour.

**ADR:** none — repairs to match existing standards, no decision for later work

### D8: Design review outcome

No critical or high findings. Applied as plan and task edits: a malformed-annotation test (DR-001), automated checks for SC-001 and SC-004 under django-cotton's real loader chain (DR-002, DR-004), an app-against-app override test in both orders (DR-003), unreachable file names left out (DR-005), the copied parser exempt from docstring rules so it stays verbatim (DR-006), the private-folder check limited to parts below `COTTON_DIR` (DR-007), descriptions parsed once at list time (DR-008), slot example content in the JSON test (DR-010). DR-009: the build's environment has the locked versions, django-cotton 2.9.0 and django-cotton-gallery 1.0.1.

**ADR:** none — review record, local to this feature

### D11: No browser check

The feature adds a management command and no page, so there is nothing to load in a browser.

**ADR:** none — local to this feature

### D13: Tests changed in the review fixes

The review found tests that held the catalog to the configured folder only (COR-001), an agreement check that repeated the catalog's own lookup rule (TST-001), and an attributes check that could not fail (TST-002). Those tests were changed rather than added beside:

- the `COTTON_DIR` test now expects the configured folder, then `cotton/`
- the hyphenated-name tests with snake-casing off now expect `hover-gallery` to find `hover_gallery`
- the usage test now excludes every folder components load from
- the agreement check now asks django-cotton for its candidate paths and Django's loader for the file, under the plain settings, with overrides, with `COTTON_DIR="components"` and with snake-casing off
- the attributes test compares a component's output with and without `{{ attrs }}`

Each was run against the mutation it guards against and failed.

**ADR:** none — local to this feature

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### Names

- **A component's name is the one a tag writes, with hyphens for underscores** (the Clarifications on names and on the search term, which give `profile_card`). As D14 records, with `COTTON_SNAKE_CASED_NAMES` on, `ComponentCatalog.written` turns `profile_card.html` into the name `profile-card` and the tag `<c-profile-card>`. Lookups accept either spelling (`ComponentCatalog.normalise`, `renders_as`).
- **Files no tag can reach are not listed** (not in the Clarifications; D8, DR-005). `ComponentCatalog.locate` skips a path with a `-` in it while names are snake-cased, or in the `cotton/` fallback folder, and a file whose name holds a `.`. The README says so.

### Where components are found

- **The fallback to `cotton/` follows django-cotton's own list of candidate paths** (the Clarification on which components are listed, and research "Which copy wins", which give the two-pass rule). `ComponentCatalog.candidate_paths` calls django-cotton's `CottonComponentNode._candidate_template_paths` when it exists, as D12 records, and uses the two-pass rule only when it does not. That method is not part of django-cotton's public API.
- **The runtime floor is django-cotton 2.9, not 2.6** (D12: "The runtime floor stays at django-cotton 2.6"). `pyproject.toml` requires `django-cotton>=2.9` (CHANGELOG v0.3.0), so every supported version has the candidate-path list, and the two-pass branch of `candidate_paths` runs only under `tests/test_catalog.py::TestComponentCatalogWithoutTheFallback`, which removes the method.
- **Every folder components load from is left out of the usage count** (research "Architecture", "Uses", which says each folder's `COTTON_DIR` subtree). As D13 records, `ComponentCatalog.uses` excludes the configured folder and the `cotton/` fallback (`component_dirs`).

### The list and the documentation

- **The JSON list gives `summary`, and it is `null` with no description** (the Clarification on machine-readable output, and US1 scenario 14, "description summary"). `Command.as_dict` writes `summary` as `null`, not an em dash, when a component has no description, and `--show --json` writes `description` as `null` too (`daisy_cotton/management/commands/cotton_components.py`; `tests/test_management/test_commands/test_cotton_components.py::TestCottonComponentsJson::test_a_component_without_a_description_has_a_null_summary`). The text list shows `—`.
- **`--show` ignores the term and the filters** (not in 011). `Command.handle` documents the named component whatever else is given (`TestCottonComponentsShowJson::test_show_ignores_the_list_filters`), and the option's help says so.
- **A name like no component suggests nothing** (the Clarification on `--show` with an unknown name, FR-012: "lists up to five components with the closest names"). `ComponentCatalog.get` passes `SUGGESTION_CUTOFF = 0.6` to `difflib.get_close_matches`, so a name close to none gives an error with no names (`TestCottonComponentsShowNotFound::test_a_name_unlike_any_component_lists_no_names`).
- **A first sentence also ends at `!` or `?`** (the edge case on first sentences, which names a full stop). `FIRST_SENTENCE` in `daisy_cotton/catalog.py` ends it at `.`, `!` or `?` followed by whitespace and a capital letter, as research "Architecture" says.

### Versions and counts

- **django-cotton-gallery 1.1.0 is locked; the copied parser names 1.0.1** (research "Planning notes answered", D8, DR-009). `daisy_cotton/annotations.py`'s header names 1.0.1, and `tests/test_annotations.py::TestAnnotationParser::test_matches_the_gallery_parser_on_every_component` passes against 1.1.0, so the copy still reads every component as the gallery does and ADR 0002 asks for no re-copy. django-cotton is locked at 2.10.0, not 2.9.0.
- **The package has 83 components, not 82** (research "Assumptions checked").
