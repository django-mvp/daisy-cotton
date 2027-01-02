# FS-001: Installing daisy-cotton and the conventions every component follows

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G3 (Every component emits accessible markup by default)

A developer installs daisy-cotton, adds it to `INSTALLED_APPS`, and writes its components as Cotton tags in any template. The package needs only Django and django-cotton, expects the host project to load daisyUI, and names no project that uses it. Every component follows the same conventions, set out once here so that the component specifications (FS-002 to FS-008) state only what is particular to each component: its attributes use daisyUI's own modifier names, `class` is added to the component's own classes and every other attribute passes through to its element, a page's context never changes it, every name it declares does something, its colours come from the semantic palette, it ships no script of its own, it is built from other components only by calling them, so a project can replace any component with a template at the same path, and inline components add no whitespace. For the people using the pages, every component renders the native element for what it is, with its role, name and state exposed, operable from the keyboard, and with the words it writes itself translatable. `<c-icon>`, which several components draw, and the template tags they share are here too.

## User stories

### US-1 — A developer installs daisy-cotton and writes its components in a template — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a Django project with django-cotton installed, **When** the developer installs `daisy-cotton` and adds `daisy_cotton` to `INSTALLED_APPS`, **Then** the app is installed and its templates sit in `templates/cotton/`, where Cotton looks for components, so every `<c-name>` tag the package ships is ready to use with no setting, URL, model or migration of its own.
2. **Given** the installed package, **When** any of its component templates renders with an empty context (`<c-icon>` given only its `name`), **Then** it renders without error.

### US-2 — A developer adds daisy-cotton without bringing in anything but Django and Cotton — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** the package, **When** its runtime dependencies are listed, **Then** they are Django 5.2 or later and django-cotton 2.9 or later, and nothing else.
2. **Given** the README, `CONTEXT.md`, `AGENTS.md`, `CONTRIBUTING.md`, the docs, the CHANGELOG, the demo, the tests and `pyproject.toml`, **When** a developer reads them, **Then** they learn what the package provides and needs (Django, Cotton, and daisyUI loaded by the project) without being told that another project hosts it, depends on it or supplied its components; the shared CI and toolchain repository `django-mvp/shared` and its `mvp-shared` bundle are named only as the source of the CI workflows and development tools.

### US-3 — A developer configures any component with daisyUI's own modifier names — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a component daisyUI gives colour classes, **When** the developer writes `variant="primary"`, **Then** the component carries daisyUI's colour class for it (`btn-primary` on a button).
2. **Given** a component daisyUI gives size classes, **When** the developer writes `size` with one of `xs`, `sm`, `md`, `lg`, `xl`, **Then** the component carries daisyUI's size class.
3. **Given** a style or behaviour modifier daisyUI names (`outline`, `ghost`, `soft`, `dash`, `active`), **When** the developer writes it as a bare attribute, **Then** the component carries its class.
4. **Given** a component given two style attributes (`outline ghost`), **When** it renders, **Then** both classes are emitted and the component does not choose between them.
5. **Given** a `variant`, `size`, `placement` or other enumerated value daisyUI does not define for that component (`variant="pink"`), **When** it renders, **Then** no modifier class is emitted for that attribute, the component renders with daisyUI's default, and nothing raises.
6. **Given** a component daisyUI gives no colour or size class (loading, radial progress, skeleton, fieldset, label), **When** the developer looks up its attributes, **Then** it takes no `variant` or `size`, and colour or size goes through `class`.
7. **Given** a component daisyUI gives placement modifiers, **When** the developer writes `placement` with daisyUI's own suffixes (`placement="end"`, or one side and one alignment such as `placement="top end"`), **Then** the component carries the matching placement classes.
8. **Given** a component whose state is shown only visually (loading, progress, radial progress, swap, status), **When** the developer writes `label`, **Then** it becomes the component's accessible name.

### US-4 — A developer turns a modifier on from a breakpoint — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a modifier daisyUI shows with a responsive prefix (`horizontal`, `vertical`, the drawer's `open`, the card's `side`), **When** the developer writes it bare, **Then** its class applies at every width.
2. **Given** the same modifier, **When** the developer writes a breakpoint name (`sm`, `md`, `lg`, `xl`, `2xl`), **Then** the class is emitted behind that prefix (`md:divider-horizontal`).
3. **Given** both directions on one component (`vertical horizontal="lg"`), **When** it renders, **Then** both classes are emitted, daisyUI's own responsive pattern.
4. **Given** a value that is not one of the five breakpoint names (`horizontal="true"`, `open="left"`), **When** it renders, **Then** no class is emitted for it and nothing raises.

### US-5 — A developer adds classes and attributes to any component — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a component given `class="ml-2"`, **When** it renders, **Then** the classes are added to the component's own on its root element, in one `class` attribute: the base class first, the caller's classes next, then the classes its attributes add (`<c-badge variant="primary" class="ml-2">` gets `badge ml-2 badge-primary`).
2. **Given** a component whose classes are all fixed (`hero`, `stat`) given no `class`, **When** it renders, **Then** its `class` attribute holds only its own classes, with no trailing space.
3. **Given** a component given an attribute it does not declare (`id`, `data-*`, `hx-*`, `x-on:click`, `aria-*`), **When** it renders, **Then** the attribute reaches its root element unchanged, unless its specification names another element for it.
4. **Given** a component with one inner surface a caller styles (the card's body, the table, the modal's box, the dropdown's panel, the avatar's frame, the text rotate's lines), **When** the developer writes `content_class`, **Then** the classes land on that inner element; a component with several named inner parts takes `<part>_class` for each (`side_class`, `start_class`, `overlay_class`, `input_class`).
5. **Given** a component that writes a default `role` or accessible name, **When** the developer gives `role` or `aria-label`, **Then** the developer's value replaces the default and the element carries exactly one such attribute.

### US-6 — A developer's page variables never change a component's markup — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a page whose template context holds a variable with the same name as an attribute the developer left out (`title`, `href`, `icon`, `text`, `class`), **When** a component renders on it, **Then** the component uses its own default and the page variable has no effect.
2. **Given** a component that draws another inside its own template (an icon in a button, a trigger in a dropdown), **When** the outer component is given `class` or another attribute, **Then** the inner component does not take it unless the outer one passes it on.

### US-7 — A developer sees every attribute a component declares take effect — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** any component template, **When** its `<c-vars>` declarations are read, **Then** the template reads every declared name as a template expression, so no declared attribute is silently dropped.

### US-8 — A developer's components take the colours of whichever daisyUI theme the project runs — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** any component template, gallery examples included, **When** its source is read, **Then** it names no literal Tailwind colour shade, `white`, `black` or hex value, and every colour comes from daisyUI's semantic palette, so the active theme colours it.

### US-9 — A developer replaces a component everywhere with a template at the same path — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a project that provides its own `cotton/icon.html` ahead of `daisy_cotton` in template resolution, **When** a page renders `<c-icon>` or a component that draws one (`<c-button icon="…">`, alert, menu item, submenu, dock item, step, calendar), **Then** the project's icon renders in every one of them.
2. **Given** a component that needs another component's output, **When** it renders, **Then** it calls that component as a Cotton component (`<c-icon>`, `<c-button>`, `<c-collapse>`, `<c-breadcrumbs.item>`), never a copy of its markup.
3. **Given** a component whose template is `name/index.html` (`modal/index.html`), **When** the project provides `cotton/modal/index.html` or `cotton/modal.html`, **Then** the project's template replaces the package's.

### US-10 — A developer draws an icon with `<c-icon>` — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-icon name="bi bi-plus-circle" />`, **When** it renders, **Then** it is an `<i>` carrying exactly those classes; the name is a class string and nothing is looked up.
2. **Given** `class="size-6"` as well, **When** it renders, **Then** the classes are added after the name's.
3. **Given** any other attribute, **When** it renders, **Then** the attribute reaches the `<i>`.

### US-11 — A developer uses the components on a page that loads no script — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** any component rendered with every slot and modifier it offers, **When** its output is read, **Then** it holds no `<script>` element and no `on…=` event handler, apart from the modal's close button and backdrop (FS-002).
2. **Given** behaviour daisyUI's CSS does not give (opening a submenu, a dropdown, a collapse, a drawer, a tab panel), **When** a user operates the component, **Then** native HTML carries it (`<details>`, the `popover` attribute, radio inputs and checkboxes, `<dialog>`), with no script.
3. **Given** the alert's `dismissible` or `delay`, or the calendar, **When** the developer uses them, **Then** the README says the project loads Alpine.js (FS-006) or Cally (FS-007) itself, and the package never loads either.

### US-12 — A developer writes a component inside a sentence — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `(<c-badge text="new" />)`, or the same with `link`, `kbd`, `status`, `icon` or `button`, **When** it renders, **Then** the component's element sits directly against the characters around it, and any space between them is one the developer typed.

### US-13 — A contributor builds a component with the shared template tags and checks — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `{% variation variant "btn" "sm,md,lg" %}`, **When** `variant` is one of the allowed values (a list or a comma-separated string), **Then** it returns `btn-<variant>`, and otherwise an empty string.
2. **Given** `{% responsive horizontal "menu-horizontal" %}`, **When** `horizontal` is `True`, a breakpoint name, or anything else, **Then** it returns `menu-horizontal`, `<breakpoint>:menu-horizontal`, or an empty string.
3. **Given** `{% one_of tag "nav,header,div" "nav" %}`, **When** `tag` is one of the allowed values, **Then** it returns it, and otherwise the default.
4. **Given** `{% unique_id "dropdown" %}`, **When** it is called twice, **Then** each call returns `dropdown-` and eight lowercase hex characters, different each time.
5. **Given** a new template in `daisy_cotton/templates/cotton/`, **When** the test suite runs, **Then** the render check, the declared-names check and the literal-colour check cover it with no list to edit.

### US-14 — A screen-reader user hears each component's role, name and state — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** any component, **When** a screen reader reaches it, **Then** it is the native element for what it is (a link, a button, a `<nav>` landmark, a `<dialog>`, a `<details>` disclosure, a `<progress>`, a native form input), with the state daisyUI's markup leaves out added (`aria-current`, `aria-disabled`, `role="switch"`).
2. **Given** an icon or decoration that carries no meaning, **When** the page is read, **Then** it is hidden from assistive technology.
3. **Given** a component that names itself by default (the breadcrumbs, the dock, the navbar, the loading indicator), **When** the developer gives `aria-label` or `label`, **Then** the developer's name replaces the default.
4. **Given** an icon-only button or a landmark that needs a name only the developer knows, **When** the developer gives none, **Then** the component invents none, and its documentation and every gallery example give one.

### US-15 — A keyboard user reaches and operates every interactive component — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a page of components, **When** a keyboard user presses Tab, **Then** focus reaches every enabled interactive element and skips disabled ones, and no enabled element carries `tabindex="-1"`.
2. **Given** a focused component, **When** the user presses Enter, Space or the arrow keys, **Then** it operates as its native element does.
3. **Given** a focused component, **When** the user looks for focus, **Then** daisyUI's visible focus style shows it, or the component's own `focus-visible` outline where daisyUI draws none (the collapse's summary).

### US-16 — A user of a site in another language hears the components' own words in that language — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a site whose active language has a translation of the package's strings, **When** a component writes a word of its own (a default accessible name, a roledescription, a visually hidden label), **Then** the word is rendered in that language.
2. **Given** any component template, **When** its markup is read, **Then** every word it writes itself is inside `{% trans %}` or `{% blocktrans %}`, and none is hard-coded.

## Behaviour

### Installing and what the host project supplies

- `pip install daisy-cotton`, then `daisy_cotton` in `INSTALLED_APPS` beside `django_cotton`. `DaisyCottonConfig` (`daisy_cotton/apps.py`) has the label `daisy_cotton` and a translated `verbose_name`. The components are templates in `daisy_cotton/templates/cotton/`, found by Django's app template loader, and the package carries a `py.typed` marker.
- Requirements (README, `pyproject.toml`): Python 3.12 or later, Django 5.2, 6.0 or 6.1, django-cotton 2.9 or later, and daisyUI 5.7 or later loaded by the project (the menu's `paged` writes `menu-paged`, which daisyUI added in 5.7.0). The package ships no CSS, no script, no settings, no models, no views, no URLs and no migrations. Its one command, `cotton_components`, is FS-010's.
- daisyUI, its themes, Tailwind and the base template are the host project's. The README says any project running daisyUI 5.7 or later satisfies the requirement. Classes that `variation` and `responsive` build while a template renders are not found by a Tailwind build that scans the project's templates, so a project whose stylesheet is built that way gets no CSS for them (https://github.com/django-mvp/daisy-cotton/issues/119).

### Which daisyUI components get a component

- One Cotton component for each base daisyUI component (G1). A component daisyUI builds from other components, or a class that only modifies another component, gets none: pagination (FS-003), aura (FS-005) and the validator (FS-007) are listed in the README with the reason, and the theme controller in the swap's template (FS-002). The accordion is the one composed component included (FS-005).
- Nothing exists because one adopter needed it, and nothing in the repository names, depends on or is shaped for a project that uses it (`CONSTITUTION.md` Article XI). An adopter that needs more overrides the component in its own project. `deptry` in the pre-commit run fails on an unused, missing or transitively relied-on dependency.

### The attribute vocabulary

- `CONSTITUTION.md` Article XIII and the README's tie-breaks: following daisyUI beats convenience, leaving it to the project beats doing it here, fewer attributes beat more.
- `variant` selects daisyUI's colour modifier, and only where daisyUI has colour classes for the component. The rating is the one exception: daisyUI colours its items with background classes, so `variant` gives each item the semantic background for that role (FS-007).
- `size` selects daisyUI's size modifier on its `xs`–`xl` scale, and only where daisyUI has size classes. A size daisyUI gives as CSS variables (the radial progress) goes through `class`.
- Style and behaviour modifiers are boolean attributes named as daisyUI names them (`outline`, `ghost`, `soft`, `dash`, `active`, `disabled`). Mutually exclusive choices with awkward names take one attribute instead, `shape` on the mask and the rating.
- `placement` is daisyUI's name for its placement modifiers, used by every component that has them, with daisyUI's own suffixes as values. Where daisyUI combines a side and an alignment (the dropdown, the tooltip, the toast) or two axes (the indicator), one value holds both words, each checked on its own.
- Direction is two boolean attributes, `horizontal` and `vertical`, never one `direction`, because daisyUI's responsive pattern puts both on one element.
- `label` is the attribute that gives an accessible name, `text` the one that gives a component its text, `icon` the one that gives an icon's classes. A part name daisyUI writes with a hyphen takes an underscore (`main_action` for `fab-main-action`, `item_1` for `diff-item-1`).
- A new attribute uses daisyUI's name for what it controls. Where daisyUI has none, it reuses a name another component already uses for the same idea before a new one is coined.
- An enumerated value daisyUI does not define emits nothing and raises nothing; two style attributes emit both classes.

### Breakpoints

- `responsive` (`daisy_cotton/templatetags/daisy_cotton.py`) returns the class for `True`, the class behind the prefix for a name in `BREAKPOINTS` (`sm`, `md`, `lg`, `xl`, `2xl`), and an empty string for anything else. Every attribute that takes a breakpoint goes through it.

### `class` and the other attributes

- A component with fixed base classes declares them as `class:merge="…"` in `<c-vars>` and writes `{{ class }}` on its root element: Cotton puts the base classes first and the caller's after them, and a component whose classes are all fixed writes no trailing space when the caller gives none. Classes from template tags (`{% variation %}`, `{% responsive %}`, `{% if %}`) follow `{{ class }}` in the element's `class` attribute. A component with no fixed base class declares `class=""` (`CONTRIBUTING.md`, "A component's own classes"). Because `class` is declared it never reaches `{{ attrs }}`, so a caller's classes are never written as a second, ignored `class` attribute.
- Every attribute a component does not declare passes through `{{ attrs }}` to its root element. Where a component's root is not the element an attribute affects, its specification names the element: the menu item's link or button (FS-003), a form component's input or its group's radios (FS-007), the swap's checkbox (FS-002).
- An inner surface a caller styles takes `content_class`; several named inner parts take `<part>_class`.
- A name that should replace a default the component writes (`role`, `aria-label`, `tabindex`) is declared, which removes it from `{{ attrs }}`, and the template writes exactly one. A hyphenated name is declared as the caller writes it (`image-full`, `pin-rows`), so Cotton strips it from the pass-through, and read with underscores (`image_full`).

### Defaults and the page's context

- A Cotton component renders its slot in the caller's context and cannot read its parent's attributes, so anything an item needs from its parent is given to the item (a radio tab's `name`, a megamenu item's `megamenu`).
- A name declared in `<c-vars>` with no default reads a variable of the same name from the page's context, or from an enclosing component's, when the caller leaves it out. So every declared name has a default (`=""`, or a value such as `placement="start"`), named slots included, and a component that calls another inside its template passes what it needs and ends the call with `only` (`<c-icon name="{{ icon }}" aria-hidden="true" only />`). Nineteen templates, the navigation components and two others, still declare names with no default, and `icon.html` declares `name` with none, since an icon without one renders nothing useful; its `class` defaults to empty, as `docs/adr/0001-icon-is-an-extension-point.md` quotes it (all listed in [decisions.md](decisions.md), "Where the code differs").
- A value Cotton passes is a string when written literally (`value="0"`) and the Python value when bound (`:value="done"`), so a template tests a meaningful falsy value against `""`, not for truthiness.

### Every declared name is read

- A name declared in `<c-vars>` is stripped from the pass-through, so a declared name the template never reads does nothing and reaches nothing. Each template reads every name it declares as a template expression; a literal attribute that only contains the word does not count.

### Colour

- A component's colours come from daisyUI's semantic roles (`primary`, `base-100` and the rest, `CONSTITUTION.md` Article XII), never a literal Tailwind shade, `white`, `black` or a hex value, in the markup or in a gallery example. The pixels of an image a gallery example embeds are that image's own.
- A component adds no utility class beyond the markup daisyUI documents for it (a surface colour, a shadow, an overlap), because it cannot take away a class it always adds; daisyUI's examples add those as utilities, and callers add them through `class`.

### Accessible markup by default

- Each component emits the element daisyUI documents and, where it is free to, the semantic one (`<nav>` for a navigation landmark, `<ol>` for steps, `<span>` for a badge so it is valid in a button), with roles and states written as ARIA requires.
- An icon or decoration that carries no meaning is hidden from assistive technology. Slotted content is the caller's, and its accessibility is the caller's responsibility; the gallery shows accessible use.
- A name the package writes itself is translatable and replaceable. A name only the caller knows (an icon-only button, a modal, a carousel, a table region) has no default; the component's description says to give one.
- Where an effect needs a pointer or a script the project supplies, the component's description says what a keyboard or screen-reader user gets instead.

### Translation

- Every word a template writes itself is wrapped in `{% trans %}` or `{% blocktrans %}` after `{% load i18n %}`; Python strings shown to a user use `gettext_lazy` (`CONSTITUTION.md` Article VIII). Fourteen templates write words of their own: `alert.html`, `breadcrumbs/index.html`, `carousel/index.html`, `carousel/item.html`, `dock/index.html`, `drawer/index.html`, `form/calendar.html`, `form/filter.html`, `form/otp.html`, `form/rating.html`, `loading.html`, `megamenu/index.html`, `modal/index.html` and `navbar.html`.

### No script of its own

- The package ships no JavaScript and no inline handler, apart from the modal's close button and backdrop, each of which calls the dialog's own `close()` in one `onclick` so they work inside a form (FS-002). Behaviour daisyUI's CSS does not give comes from native HTML. A project that wants more (smarter dropdown placement, a tab-switching script) adds it by overriding the component.
- Two components work only with a script the project loads: the alert's `dismissible` and `delay` are Alpine.js attributes (FS-006), and the calendar is drawn by Cally (FS-007). The demo loads both for the gallery (FS-009).

### Composing and replacing components

- A component that needs another's output calls it as a Cotton component, never by copying its markup (`CONSTITUTION.md` Article XIV). `<c-icon>` and `<c-button>` are the two components others draw at render time; the accordion calls `<c-collapse>` and the breadcrumbs `<c-breadcrumbs.item>`.
- A project replaces a component by providing a template at the same path, earlier in template resolution (its own template directory, or an app above `daisy_cotton` in `INSTALLED_APPS`), and the replacement reaches every place the component is used, including inside other components. django-cotton looks for `cotton/<name>.html` and then `cotton/<name>/index.html`.
- With `COTTON_SNAKE_CASED_NAMES` at its default, `<c-hover-gallery>` resolves to `hover_gallery.html`, so a template whose tag has a hyphen is named with an underscore (`hover_gallery.html`, `radial_progress.html`, `form/file_input.html`).

### `<c-icon>`

- `icon.html` writes `<i class="{{ name }} {{ class }}" {{ attrs }}></i>`: `name` is a literal class string, and nothing is resolved (`docs/adr/0001-icon-is-an-extension-point.md`). `class` defaults to empty, so a page's `class` never reaches the icon, and an override declares the same default. A project that wants names resolved (an icon font, an SVG sprite, an icon package) provides its own `cotton/icon.html`, and every component that draws an icon calls `<c-icon name="…">` exactly as it would call that override.

### Inline components

- `link`, `badge`, `kbd`, `status`, `icon` and `button` sit in running text, so their templates emit nothing outside their element: the annotations sit in one `{% comment %}` block, `{% load %}` comes before it on the same line, `<c-vars>` and the opening tag follow `{% endcomment %}` directly, and the file ends on the closing tag with no final newline, which the end-of-file hook in `.pre-commit-config.yaml` excludes by name (`CONTRIBUTING.md`, "Components used inside a sentence").

### The shared template tags

- `daisy_cotton/templatetags/daisy_cotton.py`, loaded as `{% load daisy_cotton %}`: `variation(var, klass, allowed)`, `responsive(var, klass)`, `one_of(value, allowed, default)` (the navbar's `tag`) and `unique_id(prefix)` (the dropdown's panel, the table's caption, the rating's and the filter's generated names and the filter reset's hidden label). The form components' `count_range`, `filter_options`, `rating_items` and `checked_value` are FS-007's.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **Attributes take daisyUI's own names**, and a name daisyUI lacks reuses one the package already has (Article XIII, tie-break 1).
- **Direction is two booleans that also take a breakpoint**, so `vertical horizontal="lg"` is daisyUI's responsive pattern; only daisyUI's five breakpoints produce a class.
- **`placement` for every placement modifier**, one value holding a side and an alignment where daisyUI combines them.
- **`variant` and `size` only where daisyUI has the classes**; `label` names, `text` fills.
- **`class` goes to the root; inner surfaces take `content_class`**, named parts `<part>_class`; a component's specification may name another element for the other attributes.
- **No built-in utility classes**: a component cannot take away a class it always adds.
- **Every declared name has a default**, and inner calls end in `only`, so neither the page nor an enclosing component changes a component.
- **No script**: native HTML first, the host project's script where daisyUI needs one.
- **The package names no host or consumer**; the shared CI and toolchain repository is tooling, not a host.
- **`<c-icon>` resolves nothing**; a project overrides it (ADR 0001).

## Out of scope

- Each component's own attributes, markup and stories: actions FS-002, navigation FS-003, layout FS-004, content display FS-005, feedback FS-006, form controls and their template tags FS-007, mockups FS-008.
- The gallery annotations every template carries, the gallery linter and the demo: FS-009. The `cotton_components` command and `ComponentCatalog`: FS-010.
- Pagination (FS-003), the theme controller (FS-002), aura (FS-005) and the validator (FS-007): no component, because daisyUI builds each from other components or uses it to modify another.
- A container handing its name or id to the components inside it: not part of the package today, because a Cotton component cannot read its parent's attributes; proposed in https://github.com/django-mvp/daisy-cotton/pull/186.
- daisyUI, its themes, Tailwind, any stylesheet or script, and wiring components to Django forms, paginators or the messages framework: the host project's.

## Code

- `daisy_cotton/apps.py` (`DaisyCottonConfig`), `daisy_cotton/__init__.py`, `daisy_cotton/py.typed`, `pyproject.toml` (`dependencies`, `requires-python`)
- `daisy_cotton/templatetags/daisy_cotton.py` (`variation`, `responsive`, `BREAKPOINTS`, `one_of`, `unique_id`)
- `daisy_cotton/templates/cotton/icon.html`
- `.pre-commit-config.yaml` (the `deptry` hook; the end-of-file hook's `exclude` of the six inline components)
- Tests: `tests/test_app.py`, `tests/test_render_all.py`, `tests/test_class_attribute_merge.py`, `tests/test_declared_attributes.py`, `tests/test_semantic_palette.py`, `tests/test_inline_whitespace.py`, `tests/test_icon.py`, `tests/test_templatetags/test_daisy_cotton.py` (`TestResponsive`, `TestVariation`, `TestOneOf`, `TestUniqueId`), and the no-script checks `tests/test_navigation_markup.py`, `tests/test_content_display_no_script.py`, `tests/test_animated_display_no_script.py`, `tests/test_feedback_no_script.py`
- Docs: `README.md` (Requirements, Install, Usage, Scope & philosophy), `CONTRIBUTING.md` ("When a component is done", "A component's own classes", "Components used inside a sentence"), `CONTEXT.md`, `CONSTITUTION.md` Articles VIII, XI, XII, XIII and XIV, and `docs/adr/0001-icon-is-an-extension-point.md`
