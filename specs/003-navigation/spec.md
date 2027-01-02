# FS-003: Navigation

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer gets daisyUI's navigation components as Cotton components: `<c-menu>` with its items, titles, dividers and submenus, `<c-navbar>`, `<c-link>`, `<c-breadcrumbs>`, `<c-tabs>`, `<c-dock>`, `<c-steps>` and `<c-megamenu>`. Each emits the classes daisyUI documents on the element that means the same thing: the navbar, the breadcrumb trail, the dock and the megamenu are `<nav>` landmarks with a translatable name, steps are an ordered list, and a submenu is a native disclosure. None of them ships a script. A submenu opens through `<details>`, radio tabs switch through radio inputs and daisyUI's CSS, and megamenu panels open through the browser's popover support. Items mark the current page, the current step and any unavailable entry in the markup assistive technology reads, so a screen-reader user hears where they are, and a keyboard user reaches every enabled entry but the dock's drawer toggle, and skips the rest. An item is given what it needs from its parent, a radio group's name or the megamenu's id, because a Cotton component inside another cannot read its parent's attributes. daisyUI's pagination gets no component: daisyUI builds it from a join of buttons and gives it no class of its own.

## User stories

### US-1 — A developer builds a menu — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-menu>` with no attributes, **When** it renders, **Then** it is a `<ul>` carrying `menu` alone, laid out vertically, holding the slot.
2. **Given** `size="sm"`, `horizontal` or `horizontal="lg"`, and `paged`, **When** the menu renders, **Then** it carries `menu-sm`, `menu-horizontal` or `lg:menu-horizontal`, and `menu-paged`, and a size outside `xs`–`xl` adds no size class.
3. **Given** `<c-menu.item href="/docs/" text="Docs" icon="bi bi-book">`, **When** it renders, **Then** it is an `<li>` holding an `<a href="/docs/">` whose content is the icon, drawn by `<c-icon>` and hidden from assistive technology, then the text, then the slot.
4. **Given** an item with no `href`, **When** it renders, **Then** the `<li>` holds a `<button type="button">`, and with `type="submit" form="sign-out"` that button submits the form whose id is `sign-out`.
5. **Given** `active` on an item, **When** it renders, **Then** its link or button carries `menu-active`. **Given** `disabled`, **Then** the `<li>` carries `menu-disabled`, a link loses its `href`, and a button carries the native `disabled` attribute.
6. **Given** `class="is-drawer-close:tooltip" data-tip="Docs" target="_blank"` on an item, **When** it renders, **Then** all three land on its link or button, beside `menu-active` when the item is active, and none of them reaches the `<li>` or the icon.
7. **Given** two items marked `active`, **When** the menu renders, **Then** each renders as given.
8. **Given** `<c-menu.title text="Docs">`, **When** it renders, **Then** it is an `<li>` carrying `menu-title` and holding no interactive element.
9. **Given** `<c-menu.divider>` between two items, **When** the menu renders, **Then** it is an empty `<li>`, which daisyUI draws as a line.
10. **Given** `<c-menu.submenu text="More">` holding items and another submenu, **When** it renders, **Then** it is an `<li>` holding a `<details>` whose `<summary>` shows the icon and text and whose nested `<ul>` holds the entries; it is closed unless `open` is given, and a `text` slot puts markup, such as a badge beside the label, in the summary in place of `text`.
11. **Given** `class` or another attribute on a `menu.title`, `menu.divider` or `menu.submenu`, **When** it renders, **Then** it lands on the `<li>`.

### US-2 — A keyboard user moves through a menu and opens a submenu without a pointer — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a menu with enabled and disabled entries, **When** a keyboard user presses Tab, **Then** focus reaches each enabled link and button, with daisyUI's visible focus style, and skips each disabled one.
2. **Given** a submenu, **When** the keyboard user focuses its summary and presses Enter or Space, **Then** it opens, and pressing either again closes it.

### US-3 — A screen-reader user hears which menu entry is current and which is unavailable — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** an active link entry, **When** a screen reader reaches it, **Then** it is announced as the current page (`aria-current="page"`); an active button entry is announced as the current item of its set (`aria-current="true"`).
2. **Given** a disabled link entry, **When** a screen reader reaches it, **Then** it is announced as a disabled link (`role="link"`, `aria-disabled="true"`, no `href`); a disabled button entry is announced as disabled.
3. **Given** an entry showing only an icon, with `aria-label="Settings"`, **When** a screen reader reaches it, **Then** it is announced as "Settings", because the name is written on the link or button.
4. **Given** a divider, **When** a screen reader moves through the menu, **Then** it announces no blank entry: the divider is hidden from assistive technology.

### US-4 — A developer builds a navbar — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** content in the `start`, `center` and `end` slots, **When** the navbar renders, **Then** each lands inside the matching `navbar-start`, `navbar-center` or `navbar-end` element, inside a root carrying `navbar`.
2. **Given** a slot left empty or not given, **When** it renders, **Then** that section's element is not written, and a page variable named `start`, `center` or `end` writes none either.
3. **Given** content in the default slot only, **When** it renders, **Then** it is not rendered: the navbar has no default slot, and content belongs in a section.
4. **Given** `start_class="w-auto grow min-w-0"` with content in the start slot, **When** it renders, **Then** those classes are on the `navbar-start` element and on no other; `center_class` and `end_class` do the same for their sections, and none of the three draws a section that has no content.
5. **Given** `class="bg-base-200"` and another attribute, **When** it renders, **Then** the class is merged into the root's class list and the attribute reaches the root.
6. **Given** `tag="header"` or `tag="div"`, **When** it renders, **Then** the root is that element. **Given** any other `tag`, **Then** the root is a `<nav>`.

### US-5 — A screen-reader user finds the navbar as a named navigation landmark — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a navbar, **When** a screen reader lists the page's landmarks, **Then** the navbar is a navigation landmark named by the translatable "Main".
2. **Given** `aria-label="Account"`, **When** it renders, **Then** "Account" is the landmark's name, written once.
3. **Given** `tag="header"` or `tag="div"` with no `aria-label`, **When** it renders, **Then** the bar is not a navigation landmark and carries no name; with an `aria-label`, that name is written.

### US-6 — A developer writes a link — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-link href="/x" variant="primary">`, **When** it renders, **Then** it is an `<a href="/x">` carrying `link link-primary`.
2. **Given** each of `neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning` and `error`, **When** the link renders, **Then** each gives its `link-*` class; an unknown `variant` adds no class, and with no `variant` the link takes the text colour around it.
3. **Given** `hover`, **When** the link renders, **Then** it carries `link-hover`.
4. **Given** a link with no `href`, **When** it renders, **Then** it emits no `href` attribute, rather than a placeholder `#`, and a page variable named `href` gives it none.
5. **Given** `text`, slot content, `class="font-bold"`, `target` and `rel`, **When** it renders, **Then** the text comes before the slot, the class is merged with `link`, and `target` and `rel` reach the `<a>`.
6. **Given** `See <c-link href="/" text="the guide" />.`, **When** it renders, **Then** the link sits directly against the full stop, with no whitespace added around it.

### US-7 — A developer builds a breadcrumb trail — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-breadcrumbs>` holding `<c-breadcrumbs.item>`s, **When** it renders, **Then** it is a `<nav>` carrying only `breadcrumbs` and the caller's classes, holding a `<ul>` of the items, and other attributes reach the `<nav>`.
2. **Given** an item with `href`, **When** it renders, **Then** it is an `<li>` holding an `<a href>` with the text, then the slot. **Given** an item with no `href`, **Then** the text and slot sit in a `<span>`.
3. **Given** `items`, a list of dictionaries each holding an item's `text`, `href` and `class`, **When** the trail renders, **Then** it matches the same trail written as slotted items, and the default slot is not shown.
4. **Given** `class` or another attribute on an item, **When** it renders, **Then** it lands on the `<li>` and the `href` stays on the link; a class on the trail never reaches its items.

### US-8 — A screen-reader user hears the breadcrumb trail and which step of it is the current page — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a trail, **When** a screen reader lists the page's landmarks, **Then** the trail is a navigation landmark named by the translatable "Breadcrumbs", and an `aria-label` the caller gives replaces that name, written once.
2. **Given** a trail whose last item has no `href`, **When** a screen reader reaches that item, **Then** it is announced as the current page (`aria-current="page"`), and no item with an `href` is.
3. **Given** a trail of a single item with no `href`, **When** it renders, **Then** that item is the current page.

### US-9 — A developer builds a row of tabs — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-tabs>` with `box`, `border` or `lift`, `size="lg"` and `placement="bottom"`, **When** it renders, **Then** the root `<div>` carries `tabs` with `tabs-box`, `tabs-border` or `tabs-lift`, `tabs-lg` and `tabs-bottom`; `placement="top"` gives `tabs-top`, and an unknown size or placement adds nothing.
2. **Given** a tab with neither `href` nor `name`, **When** it renders, **Then** it is a `<button type="button" role="tab">` carrying `tab`, for a project that adds its own switching script; `active` adds `tab-active`, and `disabled` adds `tab-disabled` and the native `disabled` attribute.
3. **Given** a tab with `href`, **When** it renders, **Then** it is an `<a href>` carrying `tab`; `active` adds `tab-active`, and `disabled` adds `tab-disabled` and drops the `href`.
4. **Given** `<c-tabs links>` holding link tabs, **When** it renders, **Then** the root has no role. **Given** tabs with neither `links` nor `radio`, **Then** the root has `role="tablist"`.
5. **Given** `<c-tabs radio>` holding three `<c-tabs.tab name="settings" text="…">` with panel content in their slots, **When** they render, **Then** each is an `<input type="radio" name="settings">` carrying `tab`, named by its `text` through `aria-label` and followed at once by a `<div class="tab-content">` holding its slot; `active` checks that input, `disabled` disables it, and the root has no role.
6. **Given** `class` or another attribute on a tab, **When** it renders, **Then** it reaches the link, button or radio input.
7. **Given** a page variable named `name`, `href`, `active` or `disabled`, **When** a button tab renders, **Then** it stays an enabled, inactive button tab.

### US-10 — A keyboard user switches radio tabs with the arrow keys — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** radio tabs, **When** a keyboard user tabs into them and presses an arrow key, **Then** the next tab is selected and its panel shows, with no script.
2. **Given** a disabled tab of any shape, **When** the keyboard user presses Tab, **Then** focus skips it.

### US-11 — A screen-reader user hears which tab is current or selected — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** an active link tab, **When** a screen reader reaches it, **Then** it is announced as the current page (`aria-current="page"`), and a row given `links` is not announced as a tab list.
2. **Given** a button tab, **When** a screen reader reaches it, **Then** it is announced as a tab, selected when `active` and not selected otherwise (`aria-selected`).
3. **Given** a radio tab, **When** a screen reader reaches it, **Then** it is announced by its text and whether it is checked.
4. **Given** a disabled link tab, **When** a screen reader reaches it, **Then** it is announced as a disabled link (`role="link"`, `aria-disabled="true"`).

### US-12 — A developer builds a dock — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-dock size="sm">`, **When** it renders, **Then** it is a `<nav>` carrying `dock dock-sm` and no other class but the caller's; an unknown size adds no class, and other attributes reach the `<nav>`.
2. **Given** `<c-dock.item href="/" icon="bi bi-house" label="Home">`, **When** it renders, **Then** it is an `<a href="/">` holding the icon, drawn by `<c-icon>` and hidden from assistive technology, then "Home" in a `dock-label` span; with no `label` there is no span.
3. **Given** an item with neither `href` nor `toggle`, **When** it renders, **Then** it is a `<button type="button">`.
4. **Given** `toggle="sidebar"`, **When** it renders, **Then** it is a `<label for="sidebar">` that flips that drawer's checkbox, with no `role` and no `tabindex`, and `toggle` wins over `href`.
5. **Given** `active` on an item of any shape, **When** it renders, **Then** it carries `dock-active`.
6. **Given** `class` or another attribute on an item, **When** it renders, **Then** the class is added to the item's own class list and never reaches its icon, and the attribute reaches the item.

### US-13 — A screen-reader user hears each dock item's name and which one is current — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a dock, **When** a screen reader lists the page's landmarks, **Then** the dock is a navigation landmark named by the translatable "Dock", and an `aria-label` the caller gives replaces that name, written once.
2. **Given** an item with a `label`, **When** a screen reader reaches it, **Then** it is announced by that label; a drawer toggle carries the label as its `aria-label`. **Given** an item showing only an icon, with `aria-label="Home"`, **Then** it is announced as "Home".
3. **Given** an active link item, **When** a screen reader reaches it, **Then** it is announced as the current page (`aria-current="page"`); an active button item as the current item of its set (`aria-current="true"`); an active drawer toggle announces nothing extra.

### US-14 — A developer shows progress through a process with steps — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-steps>`, **When** it renders, **Then** it is an `<ol>` carrying `steps`. **Given** `vertical`, **Then** it carries `steps-vertical`; `vertical horizontal="lg"` gives `steps-vertical lg:steps-horizontal`, `vertical="md"` gives `md:steps-vertical`, and `horizontal` alone gives `steps-horizontal`.
2. **Given** `<c-steps.step text="Register" variant="primary">`, **When** it renders, **Then** it is an `<li>` carrying `step step-primary`, each of daisyUI's eight colours gives its `step-*` class, and an unknown `variant` adds none.
3. **Given** `content="?"`, **When** the step renders, **Then** it carries `data-content="?"`, which daisyUI shows in the marker; with no `content` there is no such attribute.
4. **Given** `icon="bi bi-gift"`, **When** the step renders, **Then** the icon, drawn by `<c-icon>` and hidden from assistive technology, sits in a `step-icon` span before the text, and the step's class never reaches it.
5. **Given** text, slot content and other attributes on a step, **When** it renders, **Then** the text comes before the slot and the attributes reach the `<li>`.

### US-15 — A screen-reader user hears the steps as an ordered list and which step is in progress — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** steps, **When** a screen reader reaches them, **Then** they are announced as an ordered list.
2. **Given** a step marked `current`, **When** a screen reader reaches it, **Then** it is announced as the current step (`aria-current="step"`), and a page variable named `current` marks no step.

### US-16 — A developer builds a megamenu — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-megamenu id="site-menu">`, **When** it renders, **Then** it is a `<nav id="site-menu" popover>` carrying `megamenu max-sm:megamenu-vertical`, holding a `megamenu-active` span and then the slot.
2. **Given** `wide`, `full` or `size="md"`, **When** it renders, **Then** the root carries `megamenu-wide`, `megamenu-full` or `megamenu-md`, and an unknown size adds nothing.
3. **Given** a megamenu, **When** it renders, **Then** a `<c-button type="button">` with the translatable text "Menu", hidden from `sm` up, comes before it, and its `popovertarget` is the megamenu's id.
4. **Given** `<c-megamenu.item megamenu="site-menu" key="docs" text="Docs">`, **When** it renders, **Then** it is a `<button type="button" popovertarget="site-menu-docs">` followed by the `<div id="site-menu-docs" popover>` holding its slot.
5. **Given** three items, or two megamenus with different ids, **When** the page renders, **Then** every button targets its own panel and no id repeats.
6. **Given** `class` or another attribute on an item, **When** it renders, **Then** it lands on the item's panel; on the megamenu, it lands on the `<nav>`.

### US-17 — A keyboard user opens a megamenu panel and hears whether it is open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a megamenu, **When** a keyboard user focuses an item's button and presses Enter, **Then** its panel opens, and Escape closes it.
2. **Given** an item's button, **When** a screen reader reaches it, **Then** it is announced as expanded or collapsed, following its panel, through the native `popovertarget` and no `aria-expanded` written by the template.
3. **Given** a megamenu, **When** a screen reader lists the page's landmarks, **Then** it is a navigation landmark named by the translatable "Site", and an `aria-label` the caller gives replaces that name, written once.
4. **Given** a screen narrower than daisyUI's `sm` breakpoint, **When** the user activates the "Menu" button, **Then** the megamenu opens, laid out vertically.

## Behaviour

### Conventions

- Every component here follows the conventions in FS-001: the attribute vocabulary (`variant`, `size` on `xs`–`xl`, daisyUI's modifier names as booleans, a breakpoint as the value of a direction attribute), `class` merged into the root element's own class list, other attributes passed through to it, colour from the semantic palette, translatable text, no script of its own, and composition through Cotton components (every icon is a `<c-icon>` hidden from assistive technology, the megamenu's toggle a `<c-button>`). FS-001 also gives every declared name a default, so nothing is read from the page's context. Every navigation template still declares some names with none (FS-001's decisions.md, "Where the code differs"); the names these scenarios say a page variable leaves alone are the ones that have a default.
- Particular here: the direction attributes are daisyUI's words, `horizontal` on the menu and the steps and `vertical` on the steps, each a boolean or a breakpoint. An item never reads its parent's attributes: what it needs, a radio group's `name` or a megamenu's id, is given to the item. `class` and undeclared attributes go to the element the caller configures: the menu item's link or button, the tab's link, button or input, the megamenu item's panel; on breadcrumb, step, menu title, divider and submenu items, to the `<li>`.
- The navbar, the breadcrumb trail, the dock and the megamenu are `<nav>` landmarks with a translatable default name ("Main", "Breadcrumbs", "Dock", "Site"); each declares `aria-label`, so a caller's name replaces the default and is written once. The menu, tabs and steps are not landmarks: they usually sit inside one. A page that uses a bare menu as its main navigation wraps it or passes `role` and `aria-label`.
- A disabled link, in a menu or a row of tabs, keeps no `href` and carries `role="link"` and `aria-disabled="true"`, so it leaves the Tab order and is still announced as disabled. A disabled button carries the native `disabled` attribute.
- An active link is marked `aria-current="page"`. An active menu or dock button is marked `aria-current="true"`, and a project that wants it announced another way, such as `aria-pressed`, passes that attribute as well.
- Several items marked `active` each render as given; no component picks one.

### Menu

- `<c-menu>` is a `<ul class="menu">` taking `size`, `horizontal` (`menu-horizontal`, or `<bp>:menu-horizontal`) and `paged` (`menu-paged`, which needs daisyUI 5.7 or later). daisyUI's classes for a script to toggle, `menu-dropdown`, `menu-dropdown-toggle`, `menu-dropdown-show` and `menu-focus`, have no attribute; a project passes them through `class`.
- `<c-menu.item>` is an `<li>` holding an `<a>` when `href` is given and a `<button>` otherwise. It takes `text`, `icon`, `active`, `disabled`, `type` (the button's type, `button` by default) and `aria-label`, written on the link or button for an entry that shows only an icon. The slot follows the text inside the link or button, so a link written there would nest inside it; a project that needs a class on the list item writes that `<li>` by hand inside the menu.
- `<c-menu.title>` is an `<li class="menu-title">`; `<c-menu.divider>` an empty `<li aria-hidden="true">`.
- `<c-menu.submenu>` is an `<li>` holding `<details>`, `<summary>` and a nested `<ul>`, so it opens and closes with Enter, Space and a click without script, and nests inside itself. `open` renders it expanded. The `text` slot replaces `text` in the summary, after the icon.

### Navbar

- `<c-navbar>` writes `navbar-start`, `navbar-center` and `navbar-end` only for a slot given content. `start`, `center` and `end` are declared with empty defaults, so a page variable of the same name draws nothing. There is no default slot, because content outside the sections breaks the bar's alignment.
- `start_class`, `center_class` and `end_class` add classes to their section.
- `tag` chooses `nav` (the default), `header` or `div`; any other value gives `nav`. Only a `nav` gets the default name "Main", and a given `aria-label` is written on every element. A `header` or `div` is for a bar that holds no navigation, such as a page header with actions.

### Link

- `<c-link>` is an `<a class="link">` taking `href`, `text`, `variant` (daisyUI's eight link colours) and `hover`. With no `href` it writes none. It is laid out to emit no whitespace around itself, so it can sit inside a sentence.

### Breadcrumbs

- `<c-breadcrumbs>` builds the same trail from `items` (a list of dictionaries, each the attributes of one item, rendered with `only` so the trail's own attributes never reach them) or from slotted `<c-breadcrumbs.item>`s. Its root carries only `breadcrumbs` and the caller's classes.
- An item with `href` is a link holding its text directly; an item without is the current page, its text in a `<span aria-current="page">`. An attribute meant for the link, such as `target` or `hx-get`, goes on an `<a>` the caller writes in the item's slot.

### Tabs

- A tab's shape follows the attributes it is given: `href` makes it a link, `name` a radio input followed by its `tab-content` panel, and neither a `<button type="button" role="tab">` carrying `aria-selected`. A radio tab needs `text`, its accessible name.
- The row is a `role="tablist"` unless given `links`, which a row of link tabs takes, since a set of page links is navigation and not a tab list, or `radio`, which a row of radio tabs takes, since a `tablist` may own only tabs. Radio inputs sharing a name are already announced as a group and move with the arrow keys. The root cannot tell which shape its tabs take, so the caller says so.
- Radio tabs switch panels through the browser's radio group and daisyUI's CSS. Button tabs do not switch anything; a project adds its own script for that.

### Dock

- `<c-dock>` is a `<nav class="dock">` taking `size`, with no background or blur of its own.
- `<c-dock.item>` is a `<label for>` when `toggle` names a drawer's checkbox, a link when `href` is given, and a `<button type="button">` otherwise. It takes `icon`, `label` and `active`. The drawer toggle is a click target only: a label cannot be activated from the keyboard without a script, so it is no Tab stop, and keyboard users open the drawer through its own checkbox (https://github.com/django-mvp/daisy-cotton/issues/135 asks for a toggle the keyboard can use).

### Steps

- `<c-steps>` is an `<ol class="steps">` taking `vertical` and `horizontal`, each a boolean or a breakpoint, so steps can be vertical and turn horizontal from a breakpoint.
- `<c-steps.step>` is an `<li class="step">` taking `text`, `variant`, `current`, `content` (written to `data-content` for the marker) and `icon` (in a `step-icon` span).

### Megamenu

- `<c-megamenu>` requires an `id`. It renders daisyUI's documented markup: a small-screen "Menu" toggle drawn by `<c-button class="sm:hidden">` targeting that id, then a `<nav popover>` carrying `megamenu max-sm:megamenu-vertical`, the `megamenu-active` indicator and the items. It takes `wide`, `full` and `size`.
- `<c-megamenu.item>` takes `megamenu`, its megamenu's id, and `key`, a name unique within the megamenu, both required; its panel's id is `<megamenu>-<key>`, so two megamenus with different ids share no id. The button exposes its panel's open state natively.
- daisyUI supports at most ten megamenu items. The component does not enforce the limit; its description states it. The megamenu needs a browser that supports the `popover` attribute, as daisyUI's own does.

### Documentation and gallery

- Each component and each part is annotated for the component gallery (FS-009); the fixed-value attributes are typed as choices, so the gallery offers every value. The menu, tabs and steps examples show an item in each state, the navbar's fills all three sections and the megamenu's holds three items; the breadcrumbs and dock entries have no example of their items. The megamenu's description asks the viewer to set its `id` to `site-menu`, the id its example items point at. The README lists every component and says pagination is written with `join` and `btn`, and shows a menu built from its parts.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **Pagination has no component**: daisyUI builds it from `join` and `btn` with no class of its own, and G1 leaves out a component built from others.
- **Direction attributes take daisyUI's direction word**, `horizontal` on the menu, `vertical` and `horizontal` on the steps, each a boolean or a breakpoint.
- **An item is given what it needs from its parent**, since a Cotton component cannot read its parent's attributes: each radio tab is given its group's `name`, each megamenu item its megamenu's id and a `key`.
- **The menu item's `class` and undeclared attributes go to its link or button**, where daisyUI's menu markup puts everything a caller configures (https://github.com/django-mvp/daisy-cotton/issues/120). Breadcrumb and step items keep theirs on the `<li>`.
- **Script-only menu classes are not attributes**; a project passes them through `class`.
- **A tab with no destination is a button with `role="tab"`**; link tabs drop the tablist role through `links`, radio tabs through `radio`.
- **The navigation regions are landmarks**: navbar, breadcrumbs, dock and megamenu; the menu, tabs and steps are not.
- **The megamenu requires an id and includes its small-screen toggle**, as daisyUI documents it.
- **The link writes no `href` it was not given**, and the breadcrumbs and dock drop classes daisyUI does not define for them (`text-sm`, `bg-transparent backdrop-blur`, `daisy-cotton-breadcrumb-text`).
- **The dock's drawer toggle is not a Tab stop**, since a label cannot be activated from the keyboard without script.
- **The navbar has no default slot, and takes a section class for each section and a `tag`** (https://github.com/django-mvp/daisy-cotton/issues/139, https://github.com/django-mvp/daisy-cotton/issues/140, https://github.com/django-mvp/daisy-cotton/issues/193).

## Out of scope

- Pagination: excluded. daisyUI builds it from `join` and `btn` and gives it no class of its own; a project writes it with `<c-join>` (FS-004) and buttons (FS-002).
- Driving any of these components from Django objects, such as a URL resolver, a paginator or a menu configuration: excluded, it stays with the host project.
- Any script: switching button tabs, toggling daisyUI's script-only menu classes, and a drawer toggle the keyboard can use (https://github.com/django-mvp/daisy-cotton/issues/135) are the host project's.
- A container giving its group name or id to the components inside it, so radio tabs or megamenu items need not repeat it: proposed in https://github.com/django-mvp/daisy-cotton/issues/185, not specified here.
- The conventions every component follows and `<c-icon>`: FS-001. The button that draws the megamenu's toggle, and a dropdown holding a menu: FS-002. The drawer a dock item toggles, the footer's link groups and the join pagination is built from: FS-004.
- The gallery, its annotations and its linter: FS-009.

## Code

- `daisy_cotton/templates/cotton/menu/index.html` (`<c-menu>`), `menu/item.html` (`<c-menu.item>`), `menu/title.html` (`<c-menu.title>`), `menu/divider.html` (`<c-menu.divider>`), `menu/submenu.html` (`<c-menu.submenu>`)
- `daisy_cotton/templates/cotton/navbar.html` (`<c-navbar>`)
- `daisy_cotton/templates/cotton/link.html` (`<c-link>`)
- `daisy_cotton/templates/cotton/breadcrumbs/index.html` (`<c-breadcrumbs>`), `breadcrumbs/item.html` (`<c-breadcrumbs.item>`)
- `daisy_cotton/templates/cotton/tabs/index.html` (`<c-tabs>`), `tabs/tab.html` (`<c-tabs.tab>`)
- `daisy_cotton/templates/cotton/dock/index.html` (`<c-dock>`), `dock/item.html` (`<c-dock.item>`)
- `daisy_cotton/templates/cotton/steps/index.html` (`<c-steps>`), `steps/step.html` (`<c-steps.step>`)
- `daisy_cotton/templates/cotton/megamenu/index.html` (`<c-megamenu>`), `megamenu/item.html` (`<c-megamenu.item>`)
- `daisy_cotton/templatetags/daisy_cotton.py` (`variation`, `responsive`, `one_of`; FS-001)
- Tests: `tests/test_menu.py`, `tests/test_navbar.py`, `tests/test_link.py`, `tests/test_breadcrumbs_href_attribute.py`, `tests/test_tabs.py`, `tests/test_dock.py`, `tests/test_steps.py`, `tests/test_megamenu.py`, `tests/test_navigation_markup.py` (`TestNavigationTemplatesRunNoScript`), and `tests/test_inline_whitespace.py` and `tests/test_class_attribute_merge.py` for the link and the dock item
- Docs: `README.md` (the component list and the pagination note, the menu example), `CHANGELOG.md` (v0.1.0, v0.1.2, v0.1.3, v0.2.0, v0.4.0), `docs/ROADMAP.md` (R2)
