# daisy-cotton

[![Tests](https://github.com/django-mvp/daisy-cotton/actions/workflows/tests.yml/badge.svg)](https://github.com/django-mvp/daisy-cotton/actions/workflows/tests.yml)
[![Build](https://github.com/django-mvp/daisy-cotton/actions/workflows/build.yml/badge.svg)](https://github.com/django-mvp/daisy-cotton/actions/workflows/build.yml)
[![Publish](https://github.com/django-mvp/daisy-cotton/actions/workflows/publish.yml/badge.svg)](https://github.com/django-mvp/daisy-cotton/actions/workflows/publish.yml)
[![Coverage](https://codecov.io/gh/django-mvp/daisy-cotton/branch/main/graph/badge.svg)](https://codecov.io/gh/django-mvp/daisy-cotton)
[![PyPI](https://img.shields.io/pypi/v/daisy-cotton)](https://pypi.org/project/daisy-cotton/)
[![Development status](https://img.shields.io/pypi/status/daisy-cotton)](https://pypi.org/project/daisy-cotton/)
[![Python](https://img.shields.io/pypi/pyversions/daisy-cotton)](https://pypi.org/project/daisy-cotton/)
[![Django](https://img.shields.io/pypi/djversions/daisy-cotton)](https://pypi.org/project/daisy-cotton/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Licence](https://img.shields.io/github/license/django-mvp/daisy-cotton)](https://github.com/django-mvp/daisy-cotton/blob/main/LICENSE)

Base daisyUI-styled django-cotton components: buttons, inputs, cards, alerts and the rest of an application's furniture

Built on [daisyUI](https://daisyui.com/) and [django-cotton](https://django-cotton.com/). A project that wants daisyUI-styled Cotton components depends on this package directly: install it, add it to `INSTALLED_APPS`, and each `<c-name>` tag is ready to use. It carries no settings, no menus, no icon registry and no views of its own — see [Scope & philosophy](https://github.com/django-mvp/daisy-cotton#scope--philosophy).

## Status

Pre-1.0: names, attributes and the set of classes a component emits can change between minor versions. The [CHANGELOG](https://github.com/django-mvp/daisy-cotton/blob/main/CHANGELOG.md) is how a project finds out what has landed.

Eighty-three components are built so far: `accordion`, `alert`, `avatar`, `badge`, `breadcrumbs`, `button`, `card`, `carousel`, `chat`, `collapse`, `countdown`, `diff`, `divider`, `dock`, `drawer`, `dropdown`, `fab`, `footer`, `form.calendar`, `form.checkbox`, `form.fieldset`, `form.file-input`, `form.filter`, `form.input`, `form.label`, `form.otp`, `form.radio`, `form.range`, `form.rating`, `form.select`, `form.textarea`, `form.toggle`, `hero`, `hover-3d`, `hover-gallery`, `icon`, `indicator`, `join`, `kbd`, `link`, `list`, `loading`, `mask`, `megamenu`, `menu`, `modal`, `navbar`, `progress`, `radial-progress`, `skeleton`, `stack`, `stat`, `status`, `steps`, `swap`, `table`, `tabs`, `text-rotate`, `timeline`, `toast`, `tooltip` and `mockup.*`. Pagination has no component: daisyUI builds it from `join` and `btn` and gives it no class of its own, so write it with those two. Aura has no component either: it only decorates another element, so wrap the component to highlight in a `<div class="aura">` with daisyUI's style and size classes. Each one is documented live in the component gallery (`python manage.py runserver` from a checkout). More land as the need arises.

`<c-icon>` renders `name` as a literal CSS class string and resolves nothing itself — a project wanting name-based icon resolution provides its own override (see [docs/adr/0001](https://github.com/django-mvp/daisy-cotton/blob/main/docs/adr/0001-icon-is-an-extension-point.md)).

`<c-alert>` takes `variant` (info, success, warning, error), `soft`/`outline`/`dash` for style, and `horizontal`/`vertical` for direction, each accepting a breakpoint such as `sm`; a caller-given `role` replaces the default `role="alert"`, so `role="status"` gives a polite announcement instead of an interruption. `icon` draws an icon before the message, as it does on `<c-button>`, and an alert with no `icon` has none: `variant` sets the colour only. The icon and the dismiss button are drawn by `<c-icon>` and `<c-button>`; the dismiss button's accessible name is the translatable "Dismiss" with its glyph hidden from assistive technology. `dismissible` and `delay` need [Alpine.js](https://alpinejs.dev/) on the page — this package doesn't ship or load it. Without Alpine, the alert still renders and reads fine, but the dismiss button does nothing and `delay` never fires. `delay` hides a dismissible alert after that many milliseconds; it does nothing without `dismissible`.

`<c-toast>` pins its content to a corner or edge of the screen and has no role or live region of its own, so put alerts inside it and each keeps its own. A project rendering Django's messages framework writes:

```django
<c-toast placement="top end">
  {% for message in messages %}
    <c-alert variant="{{ message.level_tag }}" dismissible>{{ message }}</c-alert>
  {% endfor %}
</c-toast>
```

Django's `debug` level tag has no matching alert colour, so a debug message falls back to the plain alert. The same goes for any level tag a project adds through `MESSAGE_TAGS`. An alert knows nothing about message levels, so a project that wants an icon per level, or only certain levels shown, writes its own component around `<c-alert>` and makes those choices there.

`<c-menu>` is filled with `<c-menu.item>`, `<c-menu.title>`, `<c-menu.submenu>` and `<c-menu.divider>`. The divider draws a line between groups of entries, so a menu built from components needs no hand-written list item for it:

```django
<c-menu>
  <c-menu.item href="/profile/" text="Profile" />
  <c-menu.item href="/settings/" text="Settings" />
  <c-menu.divider />
  <c-menu.item text="Sign out" type="submit" form="sign-out" />
</c-menu>
```

## Requirements

- Python 3.12+
- Django 5.2, 6.0 or 6.1
- django-cotton 2.9+
- daisyUI 5.7 or later, loaded by the project

daisyUI is a hard requirement and this package does not ship it. Any project already running daisyUI 5.7 or later satisfies it, through whatever Tailwind build the project already has. The menu's `paged` attribute writes the class `menu-paged`, which daisyUI added in 5.7.0, so on an earlier release a paged menu comes out unstyled.

## Install

```bash
pip install daisy-cotton
```

Add it to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...,
    "django_cotton",
    "daisy_cotton",
]
```

## Usage

Each component is a Cotton tag named after its daisyUI component, configured through attributes that use daisyUI's own modifier names:

```html
<c-card title="Storage" border>
  Almost full.
  <c-slot name="actions">
    <c-button variant="primary" size="sm" text="Upgrade" />
  </c-slot>
</c-card>
```

Classes passed with `class` are added to the component's own, and any other attribute passes through to its root element.

## Listing the components a project can use

`cotton_components` lists every Cotton component the project can render, from its own template folders and from every installed package, so a developer finds the one that already does the job before writing another.

```console
$ python manage.py cotton_components card
<c-card>  daisy_cotton  daisyUI's card: an optional figure, a body and an optional title and actions row.
1 component
```

Each line gives the tag to write, as a template writes it (with `COTTON_SNAKE_CASED_NAMES` on, its default, `radial_progress.html` is `<c-radial-progress>`), the package it comes from (an app label, or `project` for a project-level template folder) and the first sentence of its `@description`, or `—` when there is none. A component that more than one folder provides is listed once, as the copy Django's template loaders find first, and its line ends with `(overrides <package>)`, naming the packages whose copies it hides.

| Option | Effect |
|---|---|
| `term` | Keep components whose name contains it, ignoring case. A hyphen matches an underscore. |
| `--text WORDS` | Keep components whose description contains the words, ignoring case. |
| `--package LABEL` | Keep one package's components. |
| `--show NAME` | Print one component's documentation instead of the list. It ignores the term and the filters. |
| `--json` | Print a JSON array of `name`, `tag`, `package`, `path`, `summary` and `overrides`. With `--show`, print one object. |

Every option combines with the others. A term that matches nothing prints a message and exits successfully. Files and folders that start with `_`, and files that no tag can reach (a `-` in the path while names are snake-cased, or a `.` in a file name), are not listed. The command follows the project's `COTTON_DIR` setting. With django-cotton 2.9 or later it also lists the components in `cotton/` that django-cotton falls back to when the configured folder has none of that name, and a copy in the configured folder overrides the `cotton/` one.

### Read one component's documentation

Run `python manage.py cotton_components --show card` to learn how to use a component without opening its file. It prints the tag, the file that renders, the package, the packages whose copies it overrides, the full description, every prop and every slot, and whether the component passes extra attributes to its element. It never prints the template body.

```console
$ python manage.py cotton_components --show menu.title
<c-menu.title>
File: /…/daisy_cotton/templates/cotton/menu/title.html
Package: daisy_cotton
No template uses it (dynamic <c-component is="…"> references are not counted)

A heading row inside a menu, used inside menu. It is not interactive. Attributes other than the ones below land on the list item.

Props:
  text  text  — The heading.
  class  text  — Extra classes added to the list item.
Slots:
  (default)  — Extra content shown after the text.
Passes extra attributes to its element.
```

A prop line gives its name, type, options, default and description, then `required`, `deprecated: <message>` or `hidden` when the annotation sets them. A slot line gives its name, or `(default)`, its description and its example content. A component with no annotations shows `—` for its description, `Props: none` and `Slots: none`.

The count is the number of template files, in every folder the project loads templates from, that write `<c-name` or `{% cotton name %}`. Templates inside a `COTTON_DIR` folder or the `cotton/` fallback, so other components, are not counted, and neither are dynamic `<c-component is="…">` references. A name that matches no component stops with an error that names it and lists up to five of the closest names. `--show NAME --json` prints one object with `name`, `tag`, `package`, `path`, `summary`, `overrides`, `description`, `props`, `slots`, `accepts_attrs`, `uses` and `use_paths`. `summary` and `description` are `null` when there is no description.

The same list is available from Python. `ComponentCatalog().search("card")` returns `Component` records in name order, each with `name`, `tag`, `package`, `path`, `overrides` and `summary`. `search` also takes `text=` and `package=`, and `components()` returns every component. `get("menu.title")` returns one component, or raises `ComponentNotFound`, whose `name` and `suggestions` say what was asked and which names are close. `uses(component)` returns the paths of the page templates that use it, and `component.documentation` holds its parsed props, slots and description.

## Calendar

`<c-form.calendar>` writes Cally's `<calendar-date>` element, or `<calendar-range>` with `range`, carrying daisyUI's `cally` class. It shows nothing until the project loads Cally, and this package does not. Add the module script to the page's head, pinning the version you have tested or hosting the file yourself:

```html
<script type="module" src="https://unpkg.com/cally@0.9.2"></script>
```

Cally's own attributes (`value`, `min`, `max`, `locale`, `first-day-of-week`) go on the tag and reach the calendar unchanged, `months="2"` shows two months side by side, and `class` is added to the calendar's own. The previous and next buttons hold an icon drawn by `<c-icon>` and a visually hidden name, so pass icon classes through `previous_icon` and `next_icon` unless your project's `<c-icon>` resolves names:

```html
<c-form.calendar id="delivery-calendar" min="2026-09-01" previous_icon="bi bi-chevron-left" next_icon="bi bi-chevron-right" />
<input type="hidden" name="delivery_date" id="delivery-date">
```

Cally does not write to a form itself. Its `change` event carries the chosen date in the calendar's `value`, so a few lines of script copy it into the hidden input:

```html
<script>
  document.getElementById("delivery-calendar").addEventListener("change", (event) => {
    document.getElementById("delivery-date").value = event.target.value;
  });
</script>
```

For a range the same `value` is the two dates joined with a slash, such as `2026-09-01/2026-09-07`.

## Sharing a container's props

A container is a component that shares some of its props, under a name, with the components inside it, so a page writes a group name or an id once, on the container. Inside a container, `tabs.tab` takes its `name` from the `tabs` row, so `<c-tabs name="settings">` names every radio tab in it. In the same way a `drawer.button` inside a `<c-drawer id="nav">` opens `nav`, and a `megamenu.item` inside a `<c-megamenu id="site">` builds its button and panel ids from `site`.

| Container | Shares | Name it shares under | Read by |
|---|---|---|---|
| `tabs` | `name` | `tabs` | `tabs.tab` |
| `drawer` | `id` | `drawer` | `drawer.button` |
| `megamenu` | `id` | `megamenu` | `megamenu.item` |
| `form.fieldset` | `id`, `name`, `description`, `errors` | `fieldset` | `form.input`, `form.select`, `form.textarea`, `form.checkbox`, `form.radio`, `form.toggle`, `form.range`, `form.file_input` (`aria-describedby`), and `form.radio` (`name`) |
| `join` | none | `join` | `button`, `form.input` and `form.select` (`join-item` on their root element, when the join is their nearest enclosing component) |

For your own controls inside a `form.fieldset`, write `{% inject "fieldset" as fieldset %}` and then `aria-describedby="{% described_by fieldset %}"`: the tag gives the ids of the fieldset's description and errors, each only when the fieldset has an id and renders it.

A value written on a component always wins over the one it would take from its container. The nearest enclosing container that shares under the name is the one read, and components in between are ignored, so a project component that wraps a container and shares under the same name stands in for it.

### Building your own

A container writes `{% provide %}` at the top level of its template, after its `<c-vars>`, with the name it shares under (quoted) and the names of its own props:

```django
{% load daisy_cotton %}
<c-vars id="{% unique_id 'stepper' %}" />
{% provide "stepper" id %}
<ol id="{{ id }}">{{ slot }}</ol>
```

A component inside it reads one shared value as the default of one of its own props with `{% inject %}`:

```django
{% load daisy_cotton %}
<c-vars stepper="{% inject 'stepper' 'id' %}" text />
<li data-stepper="{{ stepper }}">{{ text }}</li>
```

A generated default such as the stepper's id is made once, so the container and every component inside it, including one in the container's own template, get the same value. `{% inject "stepper" "id" %}` is an empty string when no container shares under the name. To read every shared prop, write `{% inject "stepper" as stepper %}`: `stepper` is false when there is no container, `stepper.id` is the value, and a value written as a dynamic attribute (`:items="items"`) keeps its type. A value read in `<c-vars>` reaches the component as text. Asking for a prop the container does not share raises `InjectError`, naming the container, the name it shares under and the props it shares.

A shared prop's default must not read a template variable. When a component inside the container asks for it, the default is worked out where that component sits, and the container then uses that same value, so a variable could resolve differently from the container's own place on the page. A fixed value or `{% unique_id %}` is safe.

A project component that stands in for one of the containers above shares under the same name every prop the table lists for it. A stand-in for `form.fieldset` that shares only `id` stops the controls inside it rendering, with an error that names the props it does share.

`{% load daisy_cotton %}` must be the **first line** of every template that uses `{% inject %}` in `<c-vars>`, before any comment, because django-cotton moves `<c-vars>` above a `{% load %}` that comes later. When it is missed, django-cotton prints the tag as text on the page (`{% inject 'stepper' 'id' %}`) instead of failing.

### How it works

`{% provide %}` compiles to a `ProvideNode`. `{% inject %}` asks a `ComponentStack`, the one class that reads django-cotton's render state, for the nearest enclosing component that shares under the name, and gets a `Provided` back: false when none does, indexable by prop name, with `encloses` true when the container is the component directly around the reader. All three live in `daisy_cotton.utils`. A project reads shared values through the tags and never builds them itself.

## Scope & philosophy

**What this is.** One Cotton component for each base daisyUI component, and nothing else. Two exceptions: the `cotton_components` management command, which lists every Cotton component a project can render, from any package, and the `{% provide %}` and `{% inject %}` template tags, which let a component share some of its props with the components inside it (see [Sharing a container's props](#sharing-a-containers-props)). A component that daisyUI builds out of other components, or a class that only modifies another component, gets no Cotton component of its own. The validator is one such class: add it to a control through its `class`, or to the OTP's input through `input_class`. Everything here is presentation: templates configured through attributes and themed by whatever daisyUI theme the project runs.

**What this deliberately is not.**

- **Not an application shell.** No settings, no menu system, no icon registry, no views.
- **Not page-level layout.** The `hero` container ships, but composed hero sections (the heading, copy and calls to action inside it) and other page sections stay with the project, built from these components.
- **Not a CSS framework.** daisyUI, its themes and Tailwind's preflight come from the project.
- **Not a JavaScript layer.** The package ships no scripts. A project that wants behaviour daisyUI's CSS doesn't give, such as smarter dropdown placement, adds it by overriding the component. The calendar is the one component that needs a script to show anything: it is drawn by [Cally](https://github.com/WickyNilliams/cally), which the project loads itself (see [Calendar](#calendar)). The modal's close button and backdrop each carry a one-line `onclick` that calls the dialog's own `close()`, which keeps them working inside a form. A project whose Content Security Policy blocks inline handlers overrides the modal.
- **Not coupled to Django objects.** Components take plain values. Wiring one up to a form, a paginator or the messages framework is the project's job.
- **Not shaped for any particular project.** Nothing here exists because one adopter needed it.

**Tie-breaks.** When two of these pull against each other:

1. Following daisyUI beats convenience. A component's attributes use daisyUI's own names for its modifiers rather than a friendlier parallel vocabulary.
2. Leaving it to the project beats doing it here. If only some adopters need it, they get it by overriding the component.
3. Fewer attributes beat more. Anything a component doesn't need to decide passes straight through to the markup.

## Prior art

[labbhq/labb](https://github.com/labbhq/labb) is an actively maintained django-cotton + daisyUI 5 component library covering similar ground. It is a batteries-included framework — its own CLI, reactivity layer, icon system and project scaffolder — rather than a thin base layer, and daisy-cotton's purpose here is narrower: a dependency-free set of base primitives a project drops in alongside its own choices. See [docs/contributing/brainstorm.md](https://github.com/django-mvp/daisy-cotton/blob/main/docs/contributing/brainstorm.md) for the fuller reasoning.

## Contributing

To set up a checkout, open the component gallery, run the checks or add a component, see [CONTRIBUTING](https://github.com/django-mvp/daisy-cotton/blob/main/CONTRIBUTING.md).

## Changelog

See [CHANGELOG.md](https://github.com/django-mvp/daisy-cotton/blob/main/CHANGELOG.md).

## License

MIT. See [LICENSE](https://github.com/django-mvp/daisy-cotton/blob/main/LICENSE).
