# FS-010: Listing the components a project can use

**Serves**: G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template)

A project that installs daisy-cotton gains a `cotton_components` management command. It finds every Cotton component the project can render, its own and every installed package's, the way django-cotton finds them when a page renders, and prints either one short line per component or one component's full documentation, read from the annotations at the top of its template. A developer, or a coding agent working in the project, uses it to find the component that already does the job before writing a new one: a search on any part of a name keeps the list short, and the documentation shows the props, the slots and how many of the project's templates already use the component. The same catalog is available from Python. The annotations are read by a copy of django-cotton-gallery's parser, since the gallery cannot be a runtime dependency, and the test suite checks that the copy reads every component exactly as the gallery does. The command is the one item in the package that is not a component, and it adds no runtime dependency.

## User stories

### US-1 — A developer finds the components that fit a need — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a project with components in its own template folder and in two installed apps, **When** the developer runs `cotton_components` with no arguments, **Then** it prints one line per component from all three places, sorted by name, each with its tag, its package and the first sentence of its description, followed by the number of components listed.
2. **Given** components named `card`, `card.title`, `mvp.card` and `badge`, **When** the developer runs `cotton_components card`, **Then** the first three are listed and `badge` is not.
3. **Given** the term `CARD`, **When** the command runs, **Then** it lists the same components as `card`.
4. **Given** a component file `hover_gallery.html`, **When** the list prints, **Then** it is listed as `<c-hover-gallery>`, and a search for `hover-gallery` or `hover_gallery` finds it.
5. **Given** `cotton/card/index.html` and `cotton/card/title.html`, **When** the list prints, **Then** they appear as `card` and `card.title`.
6. **Given** both `cotton/stat.html` and `cotton/stat/index.html`, **When** the list prints, **Then** `stat` appears once, from `stat.html`.
7. **Given** a project that overrides daisy-cotton's `card` in its own template folder, **When** the list prints, **Then** `card` appears once, from `project`, and its line says it overrides `daisy_cotton`.
8. **Given** a project whose settings set `COTTON_DIR = "components"`, **When** the command runs, **Then** it lists the components under `components/` in each template folder, then those under `cotton/` that django-cotton falls back to for a name `components/` does not provide, and a name found in both is the `components/` copy.
9. **Given** a component with no `@description`, **When** the list prints, **Then** its line shows an em dash in place of the description.
10. **Given** a file under `cotton/_partials/`, or a file that is not `.html`, **When** the list prints, **Then** it is not listed.
11. **Given** `--text "author"`, **When** the command runs, **Then** it lists only components whose description contains "author", ignoring case, and given a name term as well, only components that match both.
12. **Given** `--package daisy_cotton`, **When** the command runs, **Then** it lists only daisy-cotton's components.
13. **Given** a term that matches nothing, **When** the command runs, **Then** it says no component matches and exits successfully.
14. **Given** `--json`, **When** the command runs, **Then** it prints a JSON array with one object per listed component carrying its `name`, `tag`, `package`, `path`, `summary` and `overrides`.

### US-2 — A developer reads one component's documentation — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** daisy-cotton's `card`, **When** the developer runs `cotton_components --show card`, **Then** it prints the component's tag, its file path and its package first, then its full description, every prop and every slot, and never the template body.
2. **Given** a prop annotated `size:select['sm','md'] | default:"md" | description:"…"`, **When** the documentation prints, **Then** that prop shows its name, its type, its two options, its default and its description.
3. **Given** a prop annotated `required`, **When** the documentation prints, **Then** it is marked required; a prop annotated `deprecated:"…"` is marked deprecated with its message; and a prop annotated `hidden` is still shown, marked hidden.
4. **Given** a default slot and named slots, **When** the documentation prints, **Then** each slot shows its name, or that it is the default slot, its description and its example content where the annotation gives one.
5. **Given** a component that renders `{{ attrs }}`, **When** the documentation prints, **Then** it says the component passes extra attributes to its element, and for one that does not, that it does not.
6. **Given** a component that three page templates reference with `<c-card.title`, one with `{% cotton card.title %}`, and two other components use inside their own markup, **When** the documentation prints, **Then** it says four templates use it and that dynamic references are not counted.
7. **Given** a component no template uses, **When** the documentation prints, **Then** it says no template uses it.
8. **Given** a component the project overrides, **When** the developer runs `--show` for it, **Then** the documentation is that of the copy that renders, and it names the package whose copy it overrides.
9. **Given** `--show card.titel`, a name that does not exist, **When** the command runs, **Then** it exits with an error naming the term and listing up to five components with close names, `card.title` among them.
10. **Given** `--show card --json`, **When** the command runs, **Then** it prints one JSON object with the same information, including the number of templates that use the component and their paths.
11. **Given** a component with no annotations at all, **When** the documentation prints, **Then** it shows the tag, file and package, an em dash for the description, and that the component declares no props and no slots.

### US-3 — A developer finds and reads components from Python — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `ComponentCatalog().search("card")`, **When** it runs, **Then** it returns `Component` records in name order, each with `name`, `tag`, `package`, `path`, `overrides` and `summary`, and `text=` and `package=` narrow it as the command's filters do.
2. **Given** `ComponentCatalog().components()`, **When** it runs, **Then** it returns every component, once each, as the copy that renders.
3. **Given** `ComponentCatalog().get("menu.title")`, **When** it runs, **Then** it returns that component; **Given** a name no component has, **Then** it raises `ComponentNotFound`, whose `name` and `suggestions` say what was asked and which names are close.
4. **Given** `ComponentCatalog().uses(component)`, **When** it runs, **Then** it returns the sorted paths of the page templates that use the component, each once.
5. **Given** a `Component`, **When** its `documentation` is read, **Then** it holds the description, props and slots parsed from its file.

### US-4 — A contributor sees the suite fail when the package's copy of the annotation parser reads a component differently from the gallery — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** every component in the package, **When** the suite runs, **Then** each is parsed by the package's copy and by django-cotton-gallery's parser, and the two results are equal.
2. **Given** a source with a malformed `@prop`, **When** the copy parses it, **Then** the malformed annotation is left out and the description, the valid props and the slots are still read.

## Behaviour

### Finding components

- `ComponentCatalog.folders` walks each Django template engine's loaders in order, unwrapping the cached loader, and takes each loader's `get_dirs()`: the project's `TEMPLATES` `DIRS`, every installed app's `templates/` folder when the app-directories loader is in use, and django-cotton's loader's own folders. Each folder counts once, at its first position. A folder that does not exist contributes nothing.
- Components are searched under the project's `COTTON_DIR` (default `cotton`) in every folder, then, where django-cotton falls back to it, under `cotton/`. `ComponentCatalog.candidate_paths` asks django-cotton for the paths a tag is rendered from (django-cotton 2.9 and later), so the catalog follows the installed version.
- A component provided more than once is the first path django-cotton tries that has a file, in the first folder holding it: `name.html` in any folder beats `name/index.html` in an earlier one. Every other copy is recorded as overridden, by package. A package is the label of the installed app whose `templates/` folder holds the file, or `project`.
- A file or folder below the component folder whose name starts with `_`, a file that is not `.html`, a file whose name holds a `.`, and, while names are snake-cased or in the `cotton/` fallback, a path holding a `-` are not listed, since no tag reaches them. A file that cannot be read as text is listed with no description.

### Names

- A component's name is the one a tag writes: folders joined with dots, `<folder>/index.html` named after the folder, and with `COTTON_SNAKE_CASED_NAMES` on (its default) underscores written as hyphens: `radial_progress.html` is `<c-radial-progress>`. With the setting off, the file's spelling is the name.
- Names are matched ignoring case, with hyphens and underscores the same while snake-casing is on. With it off, a hyphenated name still finds an underscored file where django-cotton falls back to it, and an underscore never reaches a hyphenated file.

### The list

- One line per component, sorted by name: the tag, the package, the first sentence of the description or `—`, and `(overrides <packages>)` when it overrides others, then a count. The first sentence ends at the first `.`, `!` or `?` followed by whitespace and a capital letter, or at the end of the description, so "v1.2" or "e.g." does not cut it short.
- An optional term keeps components whose name contains it. `--text` keeps those whose description contains the words, ignoring case, and `--package` one package's. Every filter given applies. A term that matches nothing prints "No component matches." and exits successfully.
- `--json` prints the list as an array of `name`, `tag`, `package`, `path`, `summary` and `overrides`, with `summary` `null` when there is no description.

### One component's documentation

- `--show NAME` ignores the term and the filters. It prints the tag, `File:`, `Package:` with any overrides, the usage line, the full description or `—`, then `Props:` and `Slots:` (each `none` when empty), and whether the component passes extra attributes. A prop line gives its name, type, options, default, then `required`, `deprecated: <message>` or `hidden`, then its description; a slot line its name or `(default)`, its description and its example content. The template body is never printed.
- Usage is the number of template files, in every folder the project loads templates from, that write `<c-name` or `{% cotton name %}`, each counted once. Templates inside any folder components load from are not counted, since a component used in another component is a building block, not a page's choice. A dynamic `<c-component is="…">` reference is not counted, and the output says so.
- A name that matches no component stops with a `CommandError` naming it and listing up to five of the closest names, chosen by `difflib`; a name close to none lists no names.
- `--show NAME --json` prints one object with the list's fields plus `description` (`null` when empty), `props`, `slots`, `accepts_attrs`, `uses` and `use_paths`.

### Reading the annotations

- `daisy_cotton/annotations.py` is a copy of django-cotton-gallery's annotation parser and its `Prop`, `Slot` and `ParsedComponent` types, joined into one module under the gallery's MIT notice, with a header naming the version copied (ADR 0002). It is changed only by re-copying. The documentation shows what it reads: a prop with a default is never marked required, since the parser drops `required` there.
- Ruff's docstring rules and the repository's documentation check skip the copy (`pyproject.toml`), because its names are the gallery's and it stays verbatim.

### Scope and dependencies

- The command is available in any project with `daisy_cotton` in `INSTALLED_APPS`. It imports only Django, django-cotton and the package's own modules, so the package still depends on Django and django-cotton alone (Article XI of `CONSTITUTION.md`).
- The README's *Scope & philosophy* names the command as the package's one item that is not a component, and `CONTEXT.md` says it lists any Cotton component, not only this package's.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md). The maintainer's planning notes: [planning-notes.md](planning-notes.md).

- **The command lives in daisy-cotton**, the package every project built on these components installs, which widens its scope by exactly this one item.
- **No new runtime dependency**: the gallery's parser is copied, not imported, and a test holds the copy to the gallery's own reading (ADR 0002).
- **Overrides follow the template loaders**, not a rule about installed apps, so the list agrees with what a page renders.
- **The catalog follows django-cotton's fallback to `cotton/`** by asking django-cotton for its candidate paths.
- **Names are shown as a tag writes them**, so nobody copies a spelling the project does not write.
- **Usage counts page templates, not components.**
- **A miss suggests the closest names**, and **hidden props are shown**, marked hidden.
- **The output stays small**: one line per component, the full documentation only by name, never the template body.
- **The catalog is documented as a Python API**: `catalog.py` exports `Component`, `ComponentCatalog` and `ComponentNotFound`.

## Out of scope

- Rendering or previewing a component, and checking annotations for mistakes: the component gallery and its linter (FS-009).
- Changing any component or its annotations: each component family's spec (FS-002 to FS-008), and the annotation rules in FS-009.
- The conventions every component follows: FS-001.
- Template loaders other than Django's standard ones and django-cotton's own: excluded. The catalog reads each loader's `get_dirs()`.

## Code

- `daisy_cotton/management/commands/cotton_components.py` (`Command`)
- `daisy_cotton/catalog.py` (`ComponentCatalog`, `Component`, `ComponentNotFound`)
- `daisy_cotton/annotations.py` (`AnnotationParser`, `ParsedComponent`, `Prop`, `Slot`)
- `pyproject.toml` (Ruff's per-file ignore and the documentation check's exemption for `daisy_cotton/annotations.py`)
- Tests: `tests/test_catalog.py`, `tests/test_management/test_commands/test_cotton_components.py`, `tests/test_annotations.py`
- Docs: `README.md` (*Listing the components a project can use*, *Scope & philosophy*), `CONTEXT.md` (*Component*), `CHANGELOG.md` (v0.2.1), `docs/adr/0002-annotation-parser-is-a-copy.md`
