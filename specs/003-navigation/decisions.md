# FS-003 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/003-navigation-components/decisions.md (all of it: the opening, the eight unnumbered decisions and D1 to D11)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/003-navigation-components/spec.md (its Clarifications, session 2026-09-26, every question and answer)

Each section below keeps its own numbers. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to old specification 003 (navigation components, written for issue #12), now FS-003: "US4 scenario 6" is 003's user story 4, scenario 6, and "research R1" is section R1 below. A code such as ARCH-001, ARCH-002, SPEC-001 or SPEC-004 names a finding of the design review that D7 records. A file the text names on its own (`spec.md`, `plan.md`, `research.md`, `decisions.md`) belonged to 003's folder, and "the plan" is 003's `plan.md`. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), #96 the issue for gallery pages of components kept in a folder, #100 the pull request that typed fixed-value attributes as `select[…]`, and #120 the issue that moved the menu item's attributes onto its link or button. "Main" means the main branch as it stood when the text was written. Roadmap items are not cited here: an "R" followed by a number is always a section of research. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 003.

Choices made while specifying where the issue, the goals and the constitution left a gap. Each is also folded into `spec.md`.

Clarifications, session 2026-09-26, are each placed under their topic below, in the words the spec recorded them in.

## Which components, and pagination

From 003.

Clarification, session 2026-09-26:

- Q: Which navigation components are in scope? → A: Breadcrumbs, dock, link, megamenu, menu, navbar, steps and tabs. Pagination is out: daisyUI builds it from `join` and `btn` and gives it no class of its own. The README records why.

### Pagination has no component

daisyUI's pagination is a `join` of `btn` elements with no class of its own. G1 excludes a component daisyUI builds from other components, so pagination is listed in the README with that reason instead of being built. Driving pagination from a Django paginator was already out of scope for this group.

## Attribute names

From 003. The direction attributes taking a boolean or a breakpoint also bear on the conventions (FS-001).

Clarifications, session 2026-09-26:

- Q: How are direction modifiers named? → A: With daisyUI's direction word as the attribute (`horizontal` on menu, `vertical` on steps). Each takes either a boolean or a breakpoint name, the way `divider` already takes `vertical`.
- Q: Which menu modifiers become attributes? → A: `size`, `horizontal` and `paged` on the menu, `active` and `disabled` on items. `menu-dropdown`, `menu-dropdown-toggle`, `menu-dropdown-show` and `menu-focus` exist for a script to toggle, so a project that wants them passes them through `class`.

### Script-only menu classes are not attributes

`menu-dropdown`, `menu-dropdown-toggle`, `menu-dropdown-show` and `menu-focus` exist for a script to toggle. The package ships no script, so they get no attributes. A project passes them through `class`.

## Where a list item's attributes go

From 003. This topic also bears on the conventions (FS-001), which send `class` and every undeclared attribute to the root element.

Clarification, session 2026-09-26:

- Q: Where do extra attributes go on list items such as menu and breadcrumb items? → A: To the item's root element, as the constitution requires. A caller who needs full control of the link inside writes it in the item's slot. *Reversed for the menu item on 2026-10-05 (issue #120): its `class` and undeclared attributes go to its link or button. See `decisions.md`.*

### Attributes on list items go to the item's root

The constitution sends everything a component does not declare to its root element. For breadcrumb and step items that root is the `<li>`, not the link inside it. Attributes meant for the link (`target`, `hx-*`) are written on a link in the item's slot. The alternative, treating the inner link as the root, would carve an exception into the constitution for one family of components.

**Reversed for the menu item on 2026-10-05 (issue #120).** `<c-menu.item>` sends `class` and its undeclared attributes to its link or button, and its `<li>` takes none. Two things changed the answer. The workaround above never worked for the menu item: its slot renders inside the item's own `<a>` or `<button>`, so a link written there comes out nested inside another interactive element, which is invalid HTML. And daisyUI's menu markup puts everything a caller configures on the link or button: `target`, htmx attributes, a submitting button, the collapsed sidebar's tooltip. The README's first tie-break, following daisyUI, decides it. A project that needs a class on the list item writes the `<li>` by hand. Breadcrumb and step items are unchanged.

### D11 — Pre-existing tests the menu item's reversal invalidates

Added 2026-10-05 with issue #120. These change because the behaviour they pin is the behaviour being reversed, and nothing else about them does:

- `tests/test_menu.py::TestMenuItem::test_item_class_reaches_the_list_item_and_not_the_icon` pinned the caller's class on the `<li>`. It becomes `test_item_class_reaches_the_link_and_not_the_list_item_or_icon`, which still asserts the class stays off the icon.
- `tests/test_menu.py::TestMenuItem::test_other_attributes_land_on_the_list_item` pinned pass-through attributes on the `<li>`. It becomes `test_other_attributes_land_on_the_link`, with a second case for the button.
- `tests/test_menu.py::TestMenuPageContext::test_page_disabled_does_not_disable_an_item` read the list item's `class` attribute, which an enabled item no longer writes. It reads it with a default and asserts the same thing.

**ADR:** none — test maintenance under an approved change.

## Classes and defaults the old components carried

From 003.

Clarification, session 2026-09-26:

- Q: Are the extra classes breadcrumbs and dock carry today kept? → A: No. `text-sm` on breadcrumbs and `bg-transparent backdrop-blur` on the dock are not part of daisyUI's markup for either. A project that wants them passes them through `class`. Both are breaking changes and go in the CHANGELOG.

### Link loses its `href="#"` default

A placeholder `#` makes every `<c-link>` without an `href` look like a working link that goes nowhere. Emitting no `href` is honest about it. Breaking, recorded in the CHANGELOG.

### Breadcrumbs and dock lose their extra classes

`text-sm` on breadcrumbs and `bg-transparent backdrop-blur` on the dock came across with the components from django-mvp. They are not part of daisyUI's markup for either component, and the README's first tie-break is to follow daisyUI. Projects that want them add them through `class`.

### D3 — The breadcrumb text span's class goes

`breadcrumbs/item.html` wraps its text in `<span class="daisy-cotton-breadcrumb-text">`, which came across from django-mvp for a stylesheet this package does not ship. FR-002 forbids emitting a class daisyUI does not define for the component, so the class goes. The hrefless item keeps a span, because that is where `aria-current="page"` goes.

**ADR:** none — follows directly from FR-002.

## Tabs

From 003.

Clarification, session 2026-09-26:

- Q: What does a tab with no `href` render outside radio shape? → A: A `<button type="button" role="tab">`, the markup daisyUI documents. The package ships no switching script, so a project adds one if it wants it.

### Buttons, not links, for tabs with no destination

daisyUI documents button tabs with `role="tab"`. Without an `href` and outside radio shape, a tab renders that way, and a project that wants client-side switching adds its own script. Link tabs drop the tablist role, because a set of page links is navigation, not a tab widget, and mark the current page with `aria-current`.

### D1 — Tab shape follows the attributes given, and link tabs say so on the root

A tab given `href` is a link, a tab given `name` is a radio input with its panel, and any other tab is a `<button role="tab">`. A Cotton item cannot read its parent's attributes (research R1), so the radio group's `name` is given to each tab, exactly as it is given to each native radio input. The root has to know one thing the items decide: whether it is a tab widget. A `role="tablist"` holding plain links is an accessibility error, and the spec's decision is that link tabs drop that role. `<c-tabs links>` does that. daisyUI has no name for it and no other component in this package has the idea, so the attribute is named for what the caller is building.

**Revisit if:** Cotton gains a supported way for a child to read its parent's attributes.

**ADR:** none — local to the tabs component, nothing else inherits it.

### D8 — Radio tabs keep the tablist role until the accessibility run says otherwise

The review expects axe-core to flag radio inputs inside `role="tablist"` (a tablist must own tabs), which would put US4 scenario 6 against SC-004. Scenario 6 is approved and daisyUI documents that markup, so the tabs are built as specified. If the accessibility run before merging reports the violation, it goes to the maintainer as a one-line change to scenario 6: radio tabs get no container role, since native radios sharing a name already give arrow-key selection.

**ADR:** none — a question for the spec's owner, not an architectural decision.

## Landmarks

From 003.

### Navigation regions are landmarks

Breadcrumbs, dock, megamenu and navbar each render as a navigation landmark with a translatable default name. Menu, tabs and steps do not, because they usually sit inside one of those, or inside a page region that already names itself. A project that uses a bare menu as its main navigation wraps it or passes `role` and `aria-label` through.

## The megamenu

From 003.

Clarification, session 2026-09-26:

- Q: Does the megamenu include its small-screen toggle? → A: Yes. daisyUI's documented megamenu includes it, and without it the megamenu cannot be opened below `sm`.

### Megamenu requires an id and includes its toggle

Every item's panel needs a page-unique id for `popovertarget`, so the megamenu takes one required id and derives the panel ids from it. daisyUI's documented megamenu includes the small-screen toggle button, and without it the megamenu cannot be opened below `sm`, so it is part of the component.

### D2 — A megamenu item is given its megamenu's id

FR-026 builds every panel id from the megamenu's id. The item cannot read that id (research R1), so it takes it as `megamenu`, plus a `key` unique within the megamenu, and its panel id is `<megamenu>-<key>`. Both are required.

**Revisit if:** as D1.

**ADR:** none — local to the megamenu component.

## The dock's drawer toggle

From 003.

### D9 — The dock's drawer toggle is not a Tab stop

FR-022 keeps the drawer-toggle branch, and FR-005 requires every interactive element to be operable from the keyboard. A `<label role="button" tabindex="0">` can be focused but not activated by Enter or Space without a script, which FR-004 rules out. The toggle drops `role` and `tabindex`, so it is a click target only, and keyboard users open the drawer through its own `drawer-toggle` checkbox, which daisyUI leaves focusable.

**ADR:** none — local to the dock item.

## Building and review

From 003.

### D4 — Pre-existing tests the approved breaking changes invalidate

Article I forbids changing a pre-existing test without a recorded decision. These change, because the spec the maintainer approved changes the behaviour they pin, and nothing else about them does:

- `tests/test_link.py::TestLinkDefaults::test_default_href_falls_back_to_hash` pins the `href="#"` default that "Link loses its `href=\"#\"` default" removes. It becomes a test that no `href` is emitted.
- `tests/test_breadcrumbs_href_attribute.py::TestTheItemTextSpan` pins the class D3 removes. Its three cases become the same assertions about the text and slot order without the class.
- `tests/test_breadcrumbs_href_attribute.py::TestTheItemTextSpan::test_href_class_and_attrs_still_land_where_they_did` pins pass-through attributes on the `<a>`, which "Attributes on list items go to the item's root" moves to the `<li>`.

**ADR:** none — test maintenance under approved spec changes.

### D5 — The accessibility check runs against the running gallery

SC-004 is checked by axe-core and a scripted keyboard walk over each gallery entry, run once against the built components before merging, with the result in the pull request (research R7). Running it in CI needs a workflow edit and a new dependency, and SC-004 does not ask for CI. The suite asserts what the markup can show: roles, names, states and native elements.

**Revisit if:** browser tests are switched on in this repository's CI.

**ADR:** none — how this feature verifies one criterion.

### D6 — Built on main while pull request #100 is open

Open pull request #100 retypes fixed-value props as `select[…]` and edits `link.html`. This branch starts from main and types every fixed-value prop it touches as `select[…]` already, so the two agree whichever merges first. The second to merge resolves the conflict in `link.html`.

**ADR:** none — sequencing between two open branches.

### D7 — Design review applied

One design review round, verdict "request changes", no critical or high findings. Applied as plan and task edits:

- Nested `<c-icon>` and `<c-button>` calls end in `only` and receive what they need explicitly, and the megamenu toggle is `type="button"` (ARCH-001).
- A disabled link carries `role="link" aria-disabled="true"` with no `href`, so it is announced as disabled (SPEC-001).
- `start`, `center` and `end` on the navbar and `name` on a tab default to `""`, so a page-context variable of the same name cannot change the markup (ARCH-002).
- The megamenu's description tells the viewer to set `id` in the gallery playground (SPEC-004).
- `menu.item` writes a given `aria-label` on its inner link or button, where an icon-only item needs its name (review note).

**ADR:** none — plan corrections inside this feature.

### D10 — Changes made directly while finishing the build

After the components were built in three parts, four small changes were made directly, each a few lines with no design content:

- `tests/test_navigation_markup.py` checks every navigation template's source for a `<script>` element or an inline event handler (SC-005). Each part had been checked by reading the templates, not with a test.
- The steps example uses `bi bi-gift`, from the icon font the demo now loads, so the icon shows in the gallery.
- The tabs example is a button set, the shape the root's default `tablist` role is valid for. Link tabs are shown on the tab's own page and need `links` on the root.
- The megamenu's description names the id its example items point at, so the preview opens.

The branch was rebased on main after pull request #100 merged. The one conflict, `link.html`'s `variant` annotation, kept main's wording.

**ADR:** none — fixes made while finishing the build of this feature.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### The component gallery

- **Components kept in a folder now have a gallery page at their own address** (R3, "reached at `/django-cotton-gallery/<name>/index/` until a gallery release fixes the resolver"). The lock file resolves django-cotton-gallery 1.1.0 (`uv.lock`), whose `core/catalog/resolver.py` tries `<path>.html` first and then `<path>/index.html`, so `/django-cotton-gallery/menu/` opens the menu. `tests/test_gallery_links.py::TestGallerySidebarLinks::test_sidebar_link_opens_its_component` passes for `menu`, `tabs`, `dock`, `steps`, `megamenu` and `breadcrumbs` without skipping. https://github.com/django-mvp/daisy-cotton/issues/96 was closed as not planned. `pyproject.toml` still allows 1.0.0 (`django-cotton-gallery>=1.0.0,<2`), and the test keeps its skip for a release that 404s such a page.
- **Some examples FR-008 asked for are not in the entries.** `breadcrumbs/index.html` and `dock/index.html` give their default `@slot` no example, so their previews hold no items; no entry shows an icon-only menu or dock item named by `aria-label` (Edge Cases); and the tabs entry shows a set of button tabs only, as D10 chose, with link and radio tabs left to the tab's own page (`tabs/index.html`).

### Declared hyphenated names, and the breadcrumbs' accessible name

- **`form/field.html` no longer exists** (R2: "`form/field.html` already declares `help-text` and reads `{{ help_text }}`"). `form.field` was removed when the form controls were rebuilt (FS-007). Cotton still exposes a hyphenated attribute under its underscored name, and every navigation component that writes a default name reads `aria_label` that way.
- **A caller's `aria-label` now replaces the trail's default name** (R2: "That is the case for `breadcrumbs` today, so FR-006's 'the caller can override' does not yet hold there"). `daisy_cotton/templates/cotton/breadcrumbs/index.html` declares `aria-label` in its `<c-vars>` and writes the translated "Breadcrumbs" only when none is given (`tests/test_breadcrumbs_href_attribute.py::TestTheTrailLandmark::test_caller_aria_label_replaces_the_default_once`). The dock, the navbar and the megamenu do the same.

### Where a list item's attributes go

- **The menu item sends `class` and its undeclared attributes to its link or button** (the clarification on list items, and the first paragraph of "Attributes on list items go to the item's root"). Both already record the reversal: `daisy_cotton/templates/cotton/menu/item.html` writes `class` and `{{ attrs }}` on the `<a>` or `<button>`, and its `<li>` carries only `menu-disabled` when the item is disabled (CHANGELOG v0.1.3, https://github.com/django-mvp/daisy-cotton/issues/120). `menu.title`, `menu.submenu`, `menu.divider`, `breadcrumbs.item` and `steps.step` still send theirs to their `<li>`.
- **The megamenu item sends `class` and its undeclared attributes to its panel**, the `<div popover>` after its button (`megamenu/item.html`; `tests/test_megamenu.py::TestMegamenuItem::test_class_reaches_the_panel_and_no_static_expanded_state_is_written`). No section above names where they go.

### Radio tabs and the tablist role

- **The accessibility run did report the violation D8 expected, and the root still carries `role="tablist"`.** The description of https://github.com/django-mvp/daisy-cotton/pull/101 records axe reporting `aria-required-children` on radio tabs and leaves it as an open question; no answer is recorded. `daisy_cotton/templates/cotton/tabs/index.html` writes `role="tablist"` unless `links` is given, so radio tabs keep it (`tests/test_tabs.py::TestTabRadio::test_root_keeps_the_tablist_role`).

### The dock's drawer toggle

- **Still as D9 decided, and questioned since.** `dock/item.html` renders the toggle as a `<label for>` with no `role` and no `tabindex` (`tests/test_dock.py::TestDockItemToggle::test_it_is_not_a_tab_stop_and_claims_no_role`). https://github.com/django-mvp/daisy-cotton/issues/135 (open) reports that a keyboard user cannot reach or use it and proposes ways to fix it.

### Later additions no section above records

- **The menu item takes `type`**, so an entry without an `href` can submit a form named by a `form` attribute (CHANGELOG v0.1.3; `menu/item.html`).
- **The submenu takes a `text` slot**, markup put in its summary in place of the `text` attribute (CHANGELOG v0.1.2, https://github.com/django-mvp/daisy-cotton/issues/121; `menu/submenu.html`).
- **The menu has a divider component**, `menu.divider` (CHANGELOG v0.2.0, https://github.com/django-mvp/daisy-cotton/issues/142; `menu/divider.html`), and an active menu or dock button carries `aria-current="true"` (CHANGELOG v0.2.0, https://github.com/django-mvp/daisy-cotton/issues/143 and https://github.com/django-mvp/daisy-cotton/issues/149). 003's spec was edited to say both.
- **The navbar takes `start_class`, `center_class`, `end_class` and `tag`, and has no default slot** (CHANGELOG v0.4.0, https://github.com/django-mvp/daisy-cotton/issues/139, https://github.com/django-mvp/daisy-cotton/issues/140 and https://github.com/django-mvp/daisy-cotton/issues/193; `navbar.html`). 003's spec was edited to say so; when the navbar was first built its default slot sat directly inside the bar (CHANGELOG v0.1.0).
- **A button tab carries `aria-selected`**, `"true"` when `active` and `"false"` otherwise (`tabs/tab.html`; `tests/test_tabs.py::TestTabButton::test_selected_state_follows_active`).

### Browser checks

- **No test in the suite runs a browser** (R7, D5). The keyboard walk and the axe run were one scripted run in Chromium, made once against the gallery while building and never added to the suite, and their results are in the description of https://github.com/django-mvp/daisy-cotton/pull/101. The suite asserts only what rendered markup shows, and `.github/workflows/` has no browser step.
