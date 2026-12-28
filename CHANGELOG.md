# Changelog

All notable changes to this project are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

<!-- scriv-insert-here -->

## [v0.4.1] - 2026-12-28

### Changed

- CI no longer runs on draft pull requests, and a change that only touches documentation skips the test suite. The required checks keep their names and report as passed. A failing test run on `main` opens a "Tests failing on main" issue, and changes are recorded as files in `changelog.d/`.

- mvp-shared 0.8.0 is used for development tooling.

## [v0.4.0] - 2026-12-14

### Added

- `<c-alert>` takes a `title`: a short semibold title above the message, with the icon aligned to
  the top. Without it the alert is unchanged.
- `<c-hero>` takes an `overlay_class`: classes added to the overlay, such as `bg-neutral/40` to
  change how strongly it dims. Giving it draws the overlay, so `overlay` is not needed with it.
- `<c-navbar>` takes `start_class`, `center_class` and `end_class`, classes added to the matching
  section, such as `w-auto grow min-w-0` on the start section.
- `<c-navbar>` takes a `tag`: `nav` (the default), `header` or `div`. Any other value renders a
  `nav`. The default accessible name "Main" is written only on a `nav`, and an `aria-label` you
  give is written on every element. Use `header` or `div` for a bar that holds no navigation.

### Removed

- **Breaking:** `<c-navbar>` no longer has a default slot. Content there sat outside the start,
  center and end sections and broke the bar's alignment. A bar that put content in the default
  slot now renders without it: move that content into the `start`, `center` or `end` slot.

## [v0.3.1] - 2026-12-04

### Changed

- The modal's template moves from `cotton/modal.html` to `cotton/modal/index.html`, the place every
  other component with a directory uses. `<c-modal>` is unchanged. A project that overrides the
  modal at `cotton/modal/index.html` now replaces it; an override at `cotton/modal.html` still
  works, since django-cotton looks there first.

## [v0.3.0] - 2026-11-26

### Changed

- django-cotton 2.9 or later is now required, up from 2.6. 2.9.0 fixes attribute injection
  through double-quoted dynamic attribute values, following on from the fix in 2.7.1.
- Components declare their base classes with django-cotton's `class:merge`, so a component whose
  classes are all fixed, such as `hero` or `stat`, no longer ends its `class` attribute with a
  space when it is given no `class`. Where a component also adds
  classes from its attributes (a `variant`, a `size`, a modifier such as `outline`), the caller's
  classes now come straight after the base class and before those, so `<c-badge variant="primary"
  class="ml-2">` gets the classes `badge ml-2 badge-primary`, in that order. The classes on each element are
  otherwise unchanged.

## [v0.2.1] - 2026-11-26

### Added

- `manage.py cotton_components`: lists every Cotton component the project can render, from its
  own template folders and every installed package, in template-loader order. Each line gives the
  tag, the package and the first sentence of the description. A term filters by name, `--text` by
  description and `--package` by package, and `--json` prints the list as JSON. `--show NAME` prints
  one component's props, slots, file, overrides and the number of page templates that use it, as text
  or JSON, and an unknown name lists the closest names.

## [v0.2.0] - 2026-10-19

### Added

- `menu.divider`: a line between groups of entries in a menu or a submenu. It renders the empty
  list item daisyUI draws as the line, hidden from assistive technology, so a menu composed from
  components no longer needs a hand-written `<li></li>`. `class` and other attributes land on the
  list item.
- A `py.typed` marker, so a type checker in a project that imports `daisy_cotton` reads the
  package's own type hints. Before, mypy reported the module as installed but missing library
  stubs or a `py.typed` marker.

### Changed

- **Breaking.** `alert`: `variant` no longer picks an icon. An alert draws an icon only when
  `icon` is given, as `button` does, and `variant` sets the colour alone. Before, an alert with
  a `variant` and no `icon` asked `<c-icon>` for an icon named after the variant, including a
  variant the alert does not accept. In a project whose `<c-icon>` looks icons up by name, a
  message level added through `MESSAGE_TAGS` could raise and take the page down. To keep an icon
  per variant, pass `icon`, or wrap `<c-alert>` in a component of your own that maps one to the
  other.

### Fixed

- `modal` now works inside a form. Its close button and backdrop were `<form method="dialog">`
  elements, and a form inside another form is dropped by the HTML parser, so inside a form the
  close button submitted that form instead of closing the dialog. Both are now
  `<button type="button">` elements that call the dialog's `close()`, and the dialog holds no
  form. Escape still closes it. A Cancel button of your own in the `actions` slot has the same
  problem if it sits in a `method="dialog"` form: write it as
  `<c-button type="button" onclick="this.closest('dialog').close()">Cancel</c-button>`.
- `link`, `badge`, `kbd`, `status`, `icon` and `button` no longer put whitespace around
  themselves. Written next to punctuation, as in `(<c-badge text="new" />)` or
  `<c-link href="/" text="the guide" />.`, the component now sits directly against it, where
  before a space was drawn on either side.
- `menu.item`: an active entry without an `href` now carries `aria-current="true"` on its button,
  so a screen reader announces the current choice in a menu of buttons such as a language or
  theme switcher. Before, only a link was marked, and a button showed as active without being
  announced. To announce it another way, such as `aria-pressed`, pass that attribute as well.
- `dock.item`: an active item with no `href` and no `toggle` now carries `aria-current="true"` on
  its button, so a screen reader announces the current view in a dock of buttons that switch
  views on one page. Before, only a link was marked, and a button showed as active without being
  announced. To announce it another way, such as `aria-pressed`, pass that attribute as well. An
  active drawer toggle is unchanged: it is a `<label>` with no role, so it is shown as active
  and announces nothing.
- The README's requirements now ask for daisyUI 5.7 or later, where they said daisyUI 5. The
  menu's `paged` attribute writes `menu-paged`, a class daisyUI added in 5.7.0, so on an earlier
  release a paged menu rendered with no paged styling. Nothing in the package changed.

## [v0.1.3] - 2026-10-05

### Changed

- **Breaking.** `menu.item`: `class` and every attribute the component does not declare now land on
  the entry's link or button, not on the list item around it. That is the element daisyUI's menu
  markup configures, so `target`, `rel`, `download`, htmx attributes and a collapsed sidebar's
  tooltip (`class="is-drawer-close:tooltip is-drawer-close:tooltip-right"` with `data-tip`) now
  work on an entry. A project that styled the list item through `class` writes that `<li>` by
  hand inside the menu.

### Added

- `menu.item`: `type` sets the button's type on an entry without an `href`. With
  `type="submit"` and a `form` attribute, an entry such as sign-out submits a form elsewhere on
  the page.

## [v0.1.2] - 2026-10-05

### Added

- `menu.submenu`: the `text` slot, now documented in the gallery, puts markup in the group's
  summary in place of the `text` attribute, such as a badge beside the label or a label a
  collapsing sidebar hides.
- `drawer`: a `side_class` attribute adds classes to the `drawer-side` element, which the component
  writes itself. daisyUI's sidebar that collapses to icons needs
  `side_class="is-drawer-close:overflow-visible"` there so tooltips on the icon rail aren't clipped.

### Fixed

- `divider`: the gallery offers `horizontal` and `vertical` as a choice of breakpoint, as it does
  for `alert`, instead of a checkbox that could never set one.

## [v0.1.1] - 2026-09-29

### Fixed

- `button`: a class passed to the button no longer also lands on its icon. `<c-button icon="bi bi-plus"
  class="w-full">` used to render the icon as `bi bi-plus w-full`.

## [v0.1.0] - 2026-09-29

### Added

- Every component is documented in the component gallery through `@description`, `@prop` and `@slot`
  annotations at the top of its template, and the test suite enforces it: `tests/test_gallery_lint.py`
  fails on any error or warning from the gallery's linter, and `tests/test_gallery_annotations.py`
  requires one `@description`, a default `@slot` wherever a template renders `{{ slot }}`, and
  single-line annotations. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to run the checks.
- The first 21 components: `alert`, `avatar` + `avatar.group`, `badge`, `breadcrumbs` +
  `breadcrumbs.item`, `button`, `card`, `divider`, `dock` + `dock.item`, `dropdown`, `form.field`,
  `icon`, `link`, `modal`, `mockup.browser` + `mockup.window` + `mockup.phone` + `mockup.code` +
  `mockup.code.line`.
- `join`: a group of joined items such as buttons, or an input with a button. `vertical` and `horizontal` each
  take a breakpoint such as `lg`, the group has `role="group"` unless you pass `role`, and children are
  rendered with no wrapper, so give each one the `join-item` class.
- `footer` + `footer.nav`: a `<footer>` that takes `horizontal` and `vertical` (each with a breakpoint such
  as `sm`) and `placement="center"`, and link groups that are `<nav>` landmarks named by their `title`.
- `drawer` + `drawer.button`: a sidebar drawer. `id` names its toggle checkbox (never the root element),
  `open` keeps the sidebar open beside the page, from a breakpoint such as `lg` when given one, and the
  `side` slot holds the sidebar. `drawer.button` is a `<label>` for that id that opens the drawer without
  script.
- `indicator` + `indicator.item`: a badge or other item pinned to a corner of its content. Put items in the
  `items` slot and the content in the default slot; the items are always written first. `placement` takes
  one or two words from `top`, `middle`, `bottom`, `start`, `center` and `end` (`top end`, `bottom start`),
  each checked on its own, so an unknown word adds nothing.
- `hero`: the hero container. The slot lands inside `hero-content`, `overlay` adds a `hero-overlay` element
  hidden from assistive technology behind the content, and a `style` attribute such as
  `style="background-image: url(hero.jpg)"` reaches the root unchanged. Composed hero sections stay in your own markup.
- `mask`: crops an image or a block of content to one of daisyUI's fourteen shapes (`circle`, `heart`,
  `hexagon`, `squircle`, `star` and the rest), with `half="1"` or `half="2"` for one half of the shape. With
  `src` it renders an `<img>` that always carries `alt` (empty unless you set it); without `src` it wraps
  the slot in a `<div>`. An unknown `shape` or `half` adds nothing.
- `stack`: piles its children on top of each other, offset towards `placement` (`top`, `bottom`, `start`
  or `end`). Children are rendered untouched and stay visible to assistive technology.
- `<c-icon>`: a basic primitive that treats `name` as a literal CSS class string
  (`<i class="{{ name }} {{ class }}">`). This package resolves no icon pack of its own — a
  project wanting name-based resolution (an icon font, an SVG sprite, an icon-resolution package)
  provides its own `cotton/icon.html`, which shadows this one. Every other component here calls
  `<c-icon name="..." />` exactly as it would call that richer version.
- `menu`, `menu.item`, `menu.title` and `menu.submenu`. `menu` is a vertical list by default, takes `size`,
  `horizontal` (or a breakpoint such as `lg`) and `paged`. `menu.item` is a link when given `href` and a
  button otherwise, and takes `active`, `disabled`, `icon` and an `aria-label` for an icon-only entry.
  `menu.title` is a heading row, and `menu.submenu` is a collapsible group that nests and takes `open`.
- `navbar`, a top bar rendered as a `<nav>` named `Main` unless given an `aria-label`. Its `start`, `center`
  and `end` slots each become a `navbar-start`, `navbar-center` or `navbar-end` section only when given,
  and the default slot sits directly inside the bar.
- `tabs`, a row of tabs with `box`, `border` and `lift` styles, a `size` and a `placement` of `top` or
  `bottom`. The row is a `tablist` unless given `links`. `tabs.tab` is a link when given `href`, a radio
  input followed by its panel when given `name`, and a button otherwise, and takes `active` and `disabled`.
- `steps`, an ordered list showing progress, with `vertical` and `horizontal` (each a boolean or a
  breakpoint such as `lg`). `steps.step` takes a `variant` colour, `current` (written as
  `aria-current="step"`), `content` for the marker's text and an `icon` shown in the marker.
- `megamenu`, a navigation bar whose entries open panels, rendered as a `<nav popover>` named `Site`
  unless given an `aria-label`. It needs an `id`, takes `wide`, `full` and `size`, and shows a `Menu`
  button below the small breakpoint. `megamenu.item` is a button paired with the panel it opens, built
  from the megamenu's id (given as `megamenu`) and the item's `key`.
- `responsive` and `variation`, the two generic Cotton-attribute helper tags several of the
  above components use, in a small `daisy_cotton` templatetag library.
- `unique_id`, a `daisy_cotton` template tag returning a prefix plus eight lowercase hex
  characters, different on every call. `<c-dropdown>` uses it to give its panel an id when the
  caller gives none, and `<c-table>` to give its caption the id that names the scrolling region.
- `<c-swap>`: daisyUI's checkbox-driven swap. `rotate`, `flip` and `active` map to `swap-rotate`,
  `swap-flip` and `swap-active`; `label` names the checkbox for assistive technology; `checked`,
  `disabled`, `name` and `value` land on the checkbox, and everything else lands on the wrapper.
  `on` and `off` slots always render in `swap-on`/`swap-off`, and an `indeterminate` slot renders
  in `swap-indeterminate` when given. The checkbox accepts extra classes through `input_class` —
  a theme toggle is `input_class="theme-controller" value="dark"`; the theme controller has no
  component of its own, since a plain `<c-swap>` already covers it.
- `<c-fab>`: daisyUI's floating action button. The default trigger is a large circular
  `<c-button>` receiving the FAB's own extra attributes and explicitly focusable, so a click
  opens it in every browser; a `button` slot replaces it entirely. `flower` maps to `fab-flower`;
  `close` and `main_action` slots render in `fab-close`/`fab-main-action`, taking the trigger's
  place while the FAB is open. `class` lands on the wrapper only and never reaches the default
  trigger.
- `<c-table>`: daisyUI's table, wrapped in a keyboard-focusable, horizontally scrolling region
  named by its `caption` (attribute or slot) or an `aria-label`. Accepts `size` (`xs`–`xl`) and
  the booleans `zebra`, `pin-rows` and `pin-cols`; extra classes reach the `<table>` through
  `content_class` and the wrapper through `class`. The caller writes `<thead>`, `<tbody>`, rows
  and cells directly in the default slot.
- `<c-collapse>` and `<c-accordion>`: daisyUI's collapse, built on `<details>`/`<summary>` with no
  script. `<c-collapse>` accepts `title` (attribute or slot), the booleans `arrow` and `plus`, and
  `open`, which renders it already expanded without preventing the user from collapsing it again —
  daisyUI's state-locking `collapse-open`/`collapse-close` classes are not offered. `name` is not
  declared, so it passes straight through to `<details>`. `<c-accordion>` is a `<c-collapse>` that
  requires `name`: items sharing one form an exclusive group, in which opening an item closes the
  others; in a browser without grouped `<details>` support, more than one can stay open.
- `<c-stat>` and `<c-stat.group>`: daisyUI's stat, always placed inside a group even when it is
  alone. `<c-stat>` accepts `title`, `value` and `desc` (each an attribute or a named slot),
  rendered in that order, a `figure` slot and an `actions` slot; a value of `0` still renders.
  `<c-stat.group>` accepts `vertical` and `horizontal`, each a boolean or a breakpoint, as
  `stats-vertical`/`stats-horizontal` or their responsive form.
- `<c-list>` and `<c-list.row>`: daisyUI's list, a `<ul>` carrying `list` holding `<c-list.row>`
  items, each an `<li>` carrying `list-row`. A row's own children reach `list-col-grow` and
  `list-col-wrap` through their own `class`, as the row's documentation shows.
- `<c-timeline>` and `<c-timeline.item>`: daisyUI's timeline. `<c-timeline>` accepts `vertical` and
  `horizontal` (each a boolean or a breakpoint), and the booleans `compact` and `snap-icon`.
  `<c-timeline.item>` accepts `start`, `middle` and `end` (each an attribute or a named slot, only
  emitted when given) and `box`, which puts `timeline-box` on the end part, or the start part when
  given as `box="start"`. Every item carries a leading and a trailing connector line, hidden from
  assistive technology, so consecutive items join and the line stops at the first and last item.
- `<c-kbd>`: daisyUI's kbd, a `<kbd>` carrying `kbd`, holding `text` then the default slot, with
  `size` (`xs`–`xl`).
- `<c-status>`: daisyUI's status, a `<span>` carrying `status`, with `variant` (the eight daisyUI
  colours) and `size` (`xs`–`xl`). Given `label`, it is exposed to assistive technology as an image
  named by it; without one, it is hidden from assistive technology.
- `<c-carousel>` and `<c-carousel.item>`: daisyUI's carousel, a scrollable, snapping row or column of
  `<c-carousel.item>` slides. With no controls of its own it is a focusable, named `role="region"`
  carrying the translatable roledescription "carousel", scrolled by keyboard with the arrow keys once
  focused; each slide carries `role="group"` and the roledescription "slide". `snap` maps to
  `carousel-start`/`carousel-center`/`carousel-end`, and `horizontal`/`vertical` (each a boolean or a
  breakpoint) to `carousel-horizontal`/`carousel-vertical`. `aria-label` has no default: the component
  cannot invent a name. A slide accepts `id`, `class` and other attributes, so a project builds its own
  previous/next or indicator links to it with `<c-button href="#…">`.
- `<c-chat>`: daisyUI's chat, a `<div>` carrying `chat` and a `placement` class (`start`/`end`, default
  `start`), holding the default slot in a `chat-bubble` coloured by `variant` (the eight daisyUI
  colours), plus optional `image`, `header` and `footer` named slots rendered in `chat-image`,
  `chat-header` and `chat-footer`, each emitted only when given. An avatar goes in the `image` slot as
  `<c-avatar>`; the chat's side is visual only, so name the speaker in `header`.
- `<c-diff>`: daisyUI's diff, a `<figure>` carrying `diff` and `tabindex="0"`, holding `diff-item-1`
  (also focusable) and `diff-item-2` in the `item_1` and `item_2` named slots, and an empty
  `diff-resizer`, in that order. Both items stay available to assistive technology whatever the
  resizer's position; dragging it needs a pointer. `aria-label` has no default: the component cannot
  invent a name.
- `<c-hover-gallery>`: daisyUI's hover gallery, a `<figure>` carrying `hover-gallery` holding the
  default slot of images, with no width class of its own. Every image stays available to assistive
  technology; only the hover effect needs a pointer.
- `<c-hover-3d>`: daisyUI's hover 3D card, an `<a>` with `href` or a `<div>` without one, carrying
  `hover-3d`, holding the default slot followed by eight empty `<div aria-hidden="true">` zones that
  track the pointer. The content must be one element with no buttons, links or inputs of its own; a
  linked card takes its accessible name from the content's text or image alt, or from `aria-label`.
- `<c-text-rotate>`: daisyUI's text rotate, a `<span>` carrying `text-rotate` wrapping one inner
  `<span>` that holds up to six slotted lines shown one at a time in a ten-second loop, `content_class`
  reaching that inner span. A `duration-*` class on the root changes the loop's length; the loop pauses
  only while the pointer is over it, and every line stays readable to a screen reader.
- `<c-countdown>`: daisyUI's countdown, a `<span>` carrying `countdown` wrapping one inner `<span>` that
  sets `--value` and shows the number, hidden from assistive technology, followed by a visually hidden
  copy of the number so a screen reader reads it as rendered. `value` defaults to `0`; daisyUI animates
  0 through 999 and any other value is rendered as given, so it must be a number, never unvalidated user
  input. A script that animates it updates `--value`, the visible text and the hidden copy together.
  `hero`'s example shows a days, hours, minutes and seconds clock of four labelled countdowns.
- `<c-loading>`: daisyUI's loading indicator, a `<span>` carrying `loading` and `role="status"`, named
  by `label` or the translatable "Loading". Each of `spinner`, `dots`, `ring`, `ball`, `bars` and
  `infinity` adds its own class; with none given daisyUI draws the spinner, and giving more than one
  emits every class named. `size` takes the five daisyUI sizes; colour it with a text utility such as
  `text-primary` in `class`.
- `<c-tooltip>`: a wrapper carrying `tooltip` around the default slot (the trigger), followed by a
  `tooltip-content` element with `role="tooltip"` holding `tip` or, when given, the `content` slot —
  never `data-tip`, which CSS-generated text does not reliably expose to assistive technology.
  `placement` takes one side (`top`, `bottom`, `left`, `right`) and one alignment (`start`, `center`,
  `end`), `variant` takes daisyUI's seven tooltip colours, and `open` forces the hint to show. `id`
  lands on the `tooltip-content` element rather than the wrapper, so a trigger can reference it with
  `aria-describedby`.
- `<c-progress>`: a native `<progress>` carrying `progress`, `variant` taking daisyUI's eight colours,
  `max` defaulting to `100`, `value` emitted for emptiness rather than truthiness so a bound `0` still
  renders `value="0"` and a bound `None` renders no attribute at all, and `aria-label` from `label`.
- `<c-radial-progress>`: a `<div>` carrying `radial-progress` and `role="progressbar"`, with
  `aria-valuenow`/`aria-valuemin`/`aria-valuemax` and a `style` beginning `--value:<value>;` (a
  caller's `style` appended after it). `value` is required, with an empty default so a page variable
  named `value` can never leak in; the visible `<value>%` is replaced by the default slot when given.
  Size and thickness are set with `[--size:…]`/`[--thickness:…]` classes in `class`.
- `<c-toast>`: a `<div>` carrying `toast` around one or more alerts, with no `role` or live-region
  attribute of its own — the alerts inside keep their own roles, and a live region on the wrapper
  too would announce each message twice. `placement` takes one vertical position (`top`, `middle`,
  `bottom`) and one horizontal position (`start`, `center`, `end`), each word validated on its own.
  Placing the toast on the page and keeping two toasts from sharing a placement is the project's
  job; the README shows a project rendering Django's messages framework into one.
- `<c-skeleton>`: a `<div>` carrying `skeleton`, hidden from assistive technology unless `text` is
  given. Size it with `h-*`/`w-*` utility classes in `class`. `text` given as a bare attribute adds
  `skeleton-text` and leaves the default slot as the content; given a string it adds `skeleton-text`
  and renders that string as the content instead.
- `<c-form.input>`: daisyUI's text input, an `<input>` carrying `input`, `variant` (the eight daisyUI
  colours), `size` (`xs`–`xl`) and `ghost`, with `type` defaulting to `text` and accepting every
  text-like native type; checkbox, radio, range and file have their own components, and `input`
  does not refuse those types. With `start` or `end` filled it renders daisyUI's wrapped form
  instead: a `<label>` carrying `input` and the modifiers, holding the start content, the `<input>`
  and the end content, in that order; `class` lands on whichever element carries `input`, and every
  other attribute lands on the `<input>` itself. Neither slot has a default sample, so the bare
  gallery preview stays one plain `<input>`. Needs a `<c-form.label>`, an `aria-label` or an
  `aria-labelledby` for a name; `input` cannot invent one.
- `<c-form.label>`: daisyUI's label in its three forms. Above a control, `<c-form.label for="id_email"
  text="Email" />` renders `<label class="label" for="id_email">Email</label>`. Wrapping a
  checkbox, radio or toggle, the default slot holds the control and `text` follows it inside the
  same `<label>`. With `floating`, it renders daisyUI's floating label instead: a
  `<label class="floating-label">` holding the slot's control, then a `<span>` with `text`, and no
  `label` class. `class` merges into the `<label>` and every other attribute, including `for`,
  passes through.
- `<c-form.fieldset>`: daisyUI's fieldset. `legend` (attribute or named slot) renders a
  `<legend class="fieldset-legend">` as the first child, then the default slot, then `description`
  as a `<p class="label">` and `errors` as one `<div class="grid">` holding a
  `<p class="label text-error">` per message — `errors` takes a string for one line or a list (a
  Django `ErrorList` works) for one line per item. With `id`, the fieldset carries it once and the
  description and errors carry `<id>-description` and `<id>-errors`, so a control can name both in
  `aria-describedby`; without `id`, neither derived id is emitted. An empty `description` or
  `errors` renders nothing. Given as a named slot, either one is placed inside a single line, so it
  takes inline markup only.
- `<c-form.textarea>`: daisyUI's multi-line text box, a `<textarea>` carrying `textarea`, `variant`
  (the eight daisyUI colours), `size` (`xs`–`xl`) and `ghost`. The default slot becomes its value,
  exactly as written, with nothing added around it. Needs a `<c-form.label>`, an `aria-label` or an
  `aria-labelledby` for a name; `textarea` cannot invent one.
- `<c-form.select>`: daisyUI's select, following the text input's own split. Unwrapped, it is one
  `<select>` carrying `select`, `variant`, `size` and `ghost`, with the default slot as its
  `<option>` elements. With `start` or `end` filled it renders the wrapped form instead: a
  `<label>` carrying `select` and the modifiers, holding the start content, the `<select>` and the
  end content, in that order; `class` lands on whichever element carries `select`, and every other
  attribute lands on the `<select>` itself.
- `<c-form.checkbox>`: daisyUI's checkbox, a native `<input type="checkbox">` carrying `checkbox`,
  `variant` (the eight daisyUI colours) and `size` (`xs`–`xl`). `type` is written by the template
  and not accepted as an attribute. Needs a `<c-form.label>`, an `aria-label` or an `aria-labelledby`
  for a name; `checkbox` cannot invent one. Its indeterminate state can only be set from your own
  script.
- `<c-form.radio>`: daisyUI's radio, a native `<input type="radio">` carrying `radio`, `variant` and
  `size` the same way `checkbox` does. Give every radio in a group the same `name` and group them
  in a `<c-form.fieldset>` whose `legend` names the group.
- `<c-form.toggle>`: daisyUI's switch, a native `<input type="checkbox" role="switch">` carrying
  `toggle`, `variant` and `size` the same way `checkbox` does. Both `type` and `role` are written
  by the template and not accepted as attributes.
- `<c-form.file-input>`: daisyUI's file input, a native `<input type="file">` carrying `file-input`,
  `variant`, `size` and, when `ghost` is given, `file-input-ghost`.
- `<c-form.range>`: daisyUI's range, a native `<input type="range">` carrying `range`, `variant`,
  `size` and, when `vertical` is given, `range-vertical`. `min` and `max` are always emitted,
  defaulting to the browser's own `0` and `100`.
- `<c-form.filter>`: daisyUI's filter, a `<div class="filter" role="radiogroup">` of radio buttons carrying
  `btn`, written without a `<form>` so it can sit inside one. The first radio is the reset, carrying
  `filter-reset`; it shows × and is named "Clear filter" through a hidden element, which `reset_label`
  replaces. One radio follows for each entry of `options`, a value used as its own label or a
  (value, label) pair, the shape of a Django `choices` list, and `value` checks the matching one. `variant`
  and `size` become `btn-{variant}` and `btn-{size}` on every radio, and `label` names the group. `name`
  (generated when empty), `required`, `disabled` and `form` land on every radio; `id`, `class` and every
  other attribute land on the wrapper. Adds the `filter_options` template tag.
- `<c-form.calendar>`: daisyUI's calendar, Cally's `<calendar-date>` element, or `<calendar-range>` with `range`,
  carrying `cally`. `months` above one writes the count on the root and adds one `<calendar-month>` for each,
  the second onward with `offset`. `value`, `min`, `max`, `locale`, `first-day-of-week`, `id` and every other
  attribute land on the root, and `class` is added to its own. The previous and next buttons are `<span>`
  slots holding a `<c-icon>` and a visually hidden "Previous" or "Next", so each button is named; `previous_icon`
  and `next_icon` set the icons. The package ships no script: the project loads Cally, and the README shows
  how and how to copy a chosen date into a form input. Adds the `count_range` template tag.
- `<c-form.otp>`: daisyUI's one-time code field, a `<label class="otp">` holding `length` empty `<span>` boxes
  (six by default), then one text input with `maxlength`, a digits-only `pattern`, `inputmode="numeric"` and
  `autocomplete="one-time-code"`, then a visually hidden `<small>` naming it "Verification code", or `label`.
  `variant`, `size` and `joined` become `otp-{variant}`, `otp-{size}` and `otp-joined` on the label, and `class`
  is added to it. `pattern` and `inputmode` replace the defaults, `input_class` adds classes to the input (such as
  `validator`), and `id`, `name`, `value`, `required`, `disabled`, `autofocus`, `form` and every other attribute
  land on the input.
- `<c-form.rating>`: daisyUI's rating, a `<div class="rating">` grouped as a radio group named by `label`, holding
  `max` radios (five by default) that share `name` (generated when empty), with values 1 to `max`, each carrying
  `mask`, `mask-{shape}` (`star`, `star-2` or `heart`) and `bg-{variant}`, and named "1 star" to "5 stars".
  `size` becomes `rating-{size}` on the wrapper. `half` adds `rating-half` and two radios per whole value carrying
  `mask-half-1` and `mask-half-2`, valued in steps of 0.5; `clearable` adds a first `rating-hidden` radio named
  "No rating" with an empty value; `value` checks the matching radio. `readonly` renders `<div>` items instead, with
  `aria-current="true"` on the one matching `value`, and the wrapper becomes an image named "3 out of 5". `name`,
  `required`, `disabled` and `form` land on every radio; `id`, `class` and every other attribute land on the
  wrapper. Adds the `rating_items` template tag.

`avatar` takes `src`/`placeholder` with a silhouette fallback; it resolves no settings-driven user
lookup of its own. `dropdown` ships CSS-only daisyUI positioning; no JavaScript enhancement is
included. `breadcrumbs.item`'s text-wrapping hook class is `daisy-cotton-breadcrumb-text`.

Deliberately out of scope for now: anything coupled to Django's messages framework or
`Paginator`, a generic content-section wrapper, and rendering a Django form or form field —
components take plain values such as a name, a value and a list of error messages, and turning a
bound field into those values is the project's job. See
`docs/adr/0001-icon-is-an-extension-point.md` for the icon decision.

### Removed

- `form.field` is removed, with no alias or stub: rendering `<c-form.field>` now raises
  `TemplateDoesNotExist` naming `form/field`. Everything it did is built from `<c-form.fieldset>`,
  `<c-form.label>` and a control, shown below for every case its tests covered. `form.field` also
  made every control full width; the new components keep daisyUI's default width, so add
  `class="w-full"` where a field should fill its container.

  A labelled text input:

  ```html
  <!-- before -->
  <c-form.field label="Email" type="email" name="email" id="id_email" />
  <!-- after -->
  <c-form.label for="id_email" text="Email" />
  <c-form.input id="id_email" type="email" name="email" />
  ```

  Every other attribute (`id`, `value`, `disabled`, `required`, a bare `class`) reaches
  `<c-form.input>` exactly as it reached `form.field`'s control. Rich label content — a badge, a link —
  goes in `<c-form.label>`'s default slot, which comes before `text`, since `text` is a plain attribute:

  ```html
  <c-form.label for="id_email">Email <c-badge variant="success">Verified</c-badge></c-form.label>
  ```

  A textarea:

  ```html
  <!-- before -->
  <c-form.field type="textarea" label="Bio" name="bio" rows="3">Hello</c-form.field>
  <!-- after -->
  <c-form.label for="id_bio" text="Bio" />
  <c-form.textarea id="id_bio" name="bio" rows="3">Hello</c-form.textarea>
  ```

  An invalid textarea takes `variant="error" aria-invalid="true"` directly, the same way every
  control shows its own invalid state rather than inheriting one.

  A select:

  ```html
  <!-- before -->
  <c-form.field type="select" label="Plan" name="plan"><option>Free</option></c-form.field>
  <!-- after -->
  <c-form.label for="id_plan" text="Plan" />
  <c-form.select id="id_plan" name="plan"><option>Free</option></c-form.select>
  ```

  A file input:

  ```html
  <!-- before -->
  <c-form.field type="file" label="Avatar" name="avatar" accept="image/*" />
  <!-- after -->
  <c-form.label for="id_avatar" text="Avatar" />
  <c-form.file-input id="id_avatar" name="avatar" accept="image/*" />
  ```

  A checkbox:

  ```html
  <!-- before -->
  <c-form.field type="checkbox" label="Remember me" name="remember" checked />
  <!-- after -->
  <c-form.label text="Remember me"><c-form.checkbox name="remember" checked /></c-form.label>
  ```

  A radio button:

  ```html
  <!-- before -->
  <c-form.field type="radio" label="Standard" name="ship" value="std" />
  <!-- after -->
  <c-form.label text="Standard"><c-form.radio name="ship" value="std" /></c-form.label>
  ```

  A toggle:

  ```html
  <!-- before -->
  <c-form.field type="toggle" label="Notify" name="notify" />
  <!-- after -->
  <c-form.label text="Notify"><c-form.toggle name="notify" /></c-form.label>
  ```

  A checkbox, radio or toggle that also needs help text or errors wraps in a `<c-form.fieldset
  description="…">` around the labelled control, with no `legend`: the legend names a group, not a
  single control.

  ```html
  <c-form.fieldset description="Applies from your next bill.">
    <c-form.label text="Notify"><c-form.toggle name="notify" /></c-form.label>
  </c-form.fieldset>
  ```

  A field with help text:

  ```html
  <!-- before -->
  <c-form.field label="U" name="u" help-text="Digits only." />
  <!-- after -->
  <c-form.fieldset id="id_u" description="Digits only.">
    <c-form.label for="id_u-input" text="U" />
    <c-form.input id="id_u-input" name="u" aria-describedby="id_u-description" />
  </c-form.fieldset>
  ```

  The named-slot form (`<c-slot name="help_text">`) becomes `<c-form.fieldset>`'s own `description`
  slot.

  A field with errors:

  ```html
  <!-- before -->
  <c-form.field label="Email" name="email" errors="Invalid email." />
  <!-- after -->
  <c-form.fieldset id="id_email" errors="Invalid email.">
    <c-form.label for="id_email-input" text="Email" />
    <c-form.input id="id_email-input" name="email" type="email" variant="error"
             aria-invalid="true" aria-describedby="id_email-errors" />
  </c-form.fieldset>
  ```

  `errors` still takes a string or a list of strings (a Django `ErrorList` works) either way.

  An input with `prelabel` and `postlabel`:

  ```html
  <!-- before -->
  <c-form.field name="site" prelabel="https://" postlabel=".com" />
  <!-- after -->
  <c-form.input name="site">
    <c-slot name="start"><span class="label">https://</span></c-slot>
    <c-slot name="end"><span class="label">.com</span></c-slot>
  </c-form.input>
  ```

  What has no direct replacement in an attribute:

  - `hide-label` → `class="sr-only"` on the `<c-form.label>`.
  - `wrapper-class` → `class` on the `<c-form.fieldset>`.
  - `prelabel` → the control's `start` slot.
  - `postlabel` → the control's `end` slot.
  - The required asterisk `form.field` added after a label is dropped: the control's own
    `required` attribute already tells assistive technology, and a project that wants a visible
    marker writes it in the label text itself.

### Changed

- `divider`: `vertical` now emits `divider-vertical`, as daisyUI names it. Write `horizontal` to get
  what `vertical` used to give. Both accept a breakpoint such as `md`; a value that is not a
  breakpoint emits nothing.
- `divider`: `position` is renamed `placement`, and `variant` and `placement` ignore values daisyUI
  does not define.
- `divider`: the `label` slot and the undeclared `label` attribute are removed. Use the `text`
  attribute or the default slot.
- `divider`: an unlabelled divider is a `separator` (with `aria-orientation="vertical"` when
  `horizontal` is set); a labelled one has no default role. Pass `role` to replace either.
- `mockup.code.line` has no default prefix: write `prefix="$"` for a shell prompt. A line with no
  prefix (or an empty one) renders no `data-prefix` attribute.
- `mockup.phone`'s display uses the theme's base colours instead of white text on a fixed dark
  background, and no longer centres its content. To keep the old look, wrap the content in
  `<div class="grid place-content-center">`.
- `mockup.window` no longer imposes a centred 20rem-high content area; the content sits in a plain
  `<div>` and lays itself out. To keep the old layout, wrap the content in
  `<div class="grid place-content-center h-80">`.
- `mockup.browser` puts its content in a `<div>` below the toolbar, as daisyUI's markup does.
- Every mockup (`mockup.browser`, `mockup.phone`, `mockup.window`, `mockup.code`, `mockup.code.line`)
  accepts `class` and passes further attributes to its root element, and `mockup.code` is
  keyboard-focusable so a long block can be scrolled with the arrow keys. Pass `tabindex` to change
  that.
- The project is built, locked and developed with uv instead of Poetry. Contributors run `uv sync` and `uv run ...` in place of `poetry install` and `poetry run ...`, and the lockfile is now `uv.lock`. The published package is unchanged.
- Django 6.1 is supported and tested.
- The demo project is the component gallery alone: a plain Cotton and daisyUI page with a theme
  switcher, needing no other package behind it.
- `<c-button>`: `size` accepts daisyUI's full `xs`–`xl` scale (previously `sm`–`lg`); `dash`,
  `soft`, `link`, `active`, `wide`, `square` and `circle` are new booleans (on main they reached the
  element as raw attributes and did nothing); `full` is renamed `block`, daisyUI's own
  name for the modifier. `align`, `reverse` and `condition` are removed: set layout with `class`,
  put an icon after the text in the default slot, and wrap the tag in `{% if %}` for a conditional
  button. The icon is now hidden from assistive technology (`aria-hidden="true"`); an icon-only
  button needs a caller-supplied `aria-label` for its accessible name. A disabled link (`href` and
  `disabled` together) now carries `btn-disabled`, `aria-disabled="true"`, `role="button"` and
  `tabindex="-1"` instead of a native `disabled` attribute, which links cannot carry.
- `<c-modal>`: drops the inner `<c-card>` for daisyUI's own plain box, so `class` now lands on the
  `<dialog>` instead of the card — put an inner surface's own classes in `content_class`. `size`,
  `icon`, `footer` and `footer_end` are removed: put a `<c-card>` in the default slot for a card
  inside a modal, and size the box with `content_class`. The `actions` slot now renders in
  daisyUI's actions row at the foot of the box instead of the card header. `position` is renamed `placement` and
  gains `middle` alongside `top`, `bottom`, `start` and `end`. `title` now renders as a heading
  that names the dialog (`aria-labelledby`) instead of forwarding to the card.
- `<c-dropdown>`: moves to daisyUI's popover method — the trigger is a real `<button>` with
  `popovertarget`, and the browser handles opening, closing on Escape and on an outside click,
  and reporting the open state, with no script. `valign` and `halign` are replaced by a single
  `placement` taking one side and one alignment, e.g. `placement="top end"`. `full` and `hover`
  are removed: the popover method offers neither. `class` now lands on the wrapper only and
  never reaches the default trigger. The panel no longer carries `dropdown-content`, `tabindex`,
  `z-50` or a border — put those in `content_class` if a project needs them. `id` now names the
  panel instead of passing through to the wrapper or the trigger. A custom `button` slot trigger
  opens the panel only if it is a button carrying `popovertarget` set to the dropdown's `id`,
  `type="button"` and `style="anchor-name: --<id>"`, so a dropdown with a custom trigger needs an
  `id`. A `<div tabindex="0" role="button">` trigger no longer opens anything.
- `link` no longer defaults `href` to `#`: without an `href` it renders an anchor with no `href` attribute.
  Write `href="#"` to keep the old result. Its `variant` accepts daisyUI's eight link colours
  (`neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning`, `error`) and adds no class for any other value.
- `breadcrumbs` no longer adds `text-sm` to its root; pass `class="text-sm"` to keep it. The root is named
  `Breadcrumbs` by default (translated), and an `aria-label` passed by the caller replaces that name.
- A `breadcrumbs.item` puts its `class` and any other attributes on its `<li>`, where they used to land on
  the inner `<a>`. To set `target`, `hx-*` or similar on the link, write your own `<a>` in the item's slot.
  An item without `href` renders `<span aria-current="page">`. Linked items render their text directly in the
  `<a>` with no span, and the current item's span has no class. A project that styled
  `.daisy-cotton-breadcrumb-text` now targets `.breadcrumbs li > a` and `.breadcrumbs li > span`, or writes its
  own span in the item's slot.
- `<c-alert>`: adds `horizontal` and `vertical`, each taking a breakpoint such as `sm`. `variant`
  now ignores a value daisyUI does not define, instead of emitting an invalid class. A caller-given
  `role` now replaces the default `role="alert"` instead of being written a second time, so
  `role="status"` gives a polite announcement. The dismiss button is now drawn by `<c-button>`,
  with the translatable accessible name "Dismiss" and its `✕` glyph hidden from assistive
  technology; it was a plain `<button>` named only by that glyph. The icon is now hidden from
  assistive technology. `delay` now accepts only a whole number of milliseconds: any other value is
  ignored and the alert stays until dismissed. A page variable named after one of the alert's attributes no longer leaks into it.
- `dock` renders as a `<nav>` named `Dock` by default (translated; an `aria-label` passed by the caller replaces
  it) instead of a `<div>`, and no longer adds `bg-transparent backdrop-blur`; pass them through `class` to keep them.
  A `dock.item` with no `href` and no `toggle` is now a `<button type="button">`, its icon is hidden from
  assistive technology, and the drawer-toggle item no longer has `role="button" tabindex="0"`, so it is no
  longer a Tab stop.
- `<c-card>` is rebuilt around daisyUI's own card structure. `icon`, `badges`, `footer`, `footer_end`
  and `tight` are removed: put an icon or a badge in the `title` slot instead, put footer content in
  the body or the `actions` slot, and use `content_class="p-0"` in place of `tight`. `body_class` is
  renamed `content_class`. `actions` now renders in a `card-actions` row at the foot of the body
  instead of the header. The built-in `bg-base-100 shadow-sm` surface is gone; add it through `class`
  where it is still wanted. Adds `size` (`xs`–`xl`), the booleans `border`, `dash` and `image-full`,
  `side` (a boolean or a breakpoint, as `card-side` or `<bp>:card-side`), and a `figure` slot rendered
  in a `<figure>` before the body.
- `responsive`, the `daisy_cotton` template tag behind every attribute that takes a breakpoint,
  now ignores a string that is not one of `sm`, `md`, `lg`, `xl`, `2xl` and emits no class for it —
  it previously emitted a class for any non-empty string.
- `<c-badge>` renders a `<span>` instead of a `<div>`, so it is valid inside a button. `size` gains
  `xs`, `md` and `xl` alongside the existing `sm` and `lg`; the booleans `dash`, `soft` and `ghost`
  are added alongside `outline`. Extra attributes, including data attributes, now reach the badge
  through `{{ attrs }}`, which they previously did not. The internal `size_opts` map and its
  `get_item` lookup are removed.
- `<c-avatar>`'s `status` is renamed `online`/`offline` (`avatar-online`/`avatar-offline`), a
  boolean each instead of one `select`. `size`, `size_options`, `shape` and `variant` are removed:
  the image frame's width and shape now go through `content_class`, which replaces the
  `w-12 rounded-full` default (plus `bg-neutral text-neutral-content` whenever there is no `src`,
  including the silhouette) entirely rather than adding to it. `alt` now defaults to empty instead
  of `"User avatar"`. The silhouette's muted `bg-base-300 text-base-content/40` colours are gone;
  it now takes the same neutral placeholder colours as initials text. `<c-avatar.group>`'s `size`
  and `space_options` (and its `get_item` lookup) are removed; the overlap between avatars, such as
  `-space-x-6`, now goes entirely through `class`, and the group spreads extra attributes through
  `{{ attrs }}`, which it previously did not.
