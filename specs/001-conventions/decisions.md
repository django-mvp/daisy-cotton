# FS-001 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/decisions.md ("What counts as naming a host or consumer", "Demo and tests are in scope too": the package names no host or consumer)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/001-gallery-demo/spec.md (its Clarifications, the three questions on naming another project: the shared toolchain repository, CHANGELOG provenance, the demo and tests)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/003-navigation-components/decisions.md ("Attributes on list items go to the item's root", D10: where attributes go, and the navigation group's no-script test)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/003-navigation-components/spec.md (its Clarifications on naming direction modifiers and on where attributes go on list items)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/decisions.md ("`placement` for placement", "Direction as two booleans that also take a breakpoint", D5, D9 to D13: attribute names, a caller's `role`, defaults, breakpoints, the literal-colour test)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/spec.md (its Clarification on how direction, placement and open state are named across components)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/005-action-components/decisions.md ("`placement` replaces `valign`, `halign` and `position`", "`content_class` for inner surfaces", D6: placement, inner surfaces, the default for `class`)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/005-action-components/spec.md (its Clarifications on naming placement and on which element receives `class`)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/006-content-display-components/decisions.md ("The card and avatar group drop their built-in utility classes", "`content_class` names every inner surface", "Responsive modifiers take a breakpoint value", D6: built-in utilities, inner surfaces, breakpoints, the content group's no-script test)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/006-content-display-components/spec.md (its Clarifications on the inner element's extra-classes attribute and on responsive direction)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/007-animated-display-components/decisions.md (D8, D10: how a translation is tested, and template file names)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/008-feedback-components/decisions.md ("No `variant` on loading, radial progress or skeleton", "`label` is the accessible-name attribute": when a component takes `variant`, and the accessible-name attribute)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/008-feedback-components/spec.md (its Clarifications on `variant` where daisyUI has no colour class, and on the accessible-name attribute)

Each section below keeps its own numbers. An R-number (a section of research), a D-number (a decision), and an FR-, SC- or US-number belong to the old specification named in its section's "From" line; a T-number names a task in that specification's task list, and an id such as SPEC-001, ARCH-002 or LAY-006 a finding of a design or code review of it. The old specifications are named by their numbers: 001 (the component gallery as the whole demo, now FS-009, whose story about describing the package on its own terms is FS-001's), 003 (navigation, now FS-003), 004 (layout, now FS-004, its mockups FS-008), 005 (actions, now FS-002), 006 and 007 (content display and animated display, now FS-005), 008 (feedback, now FS-006), 009 and 010 (form controls and specialised inputs, now FS-007). Where a section names another old specification in its old "FS-0NN" form, the number is replaced by the new specification that holds it, and an R- or D-number after it is still that old specification's own, kept in the new specification's research or decisions under the matching "From" line. Each section from 003 to 010 is about a convention every component follows, and is also kept, whole, by the specification of the component family it came from. The sections from 001 are about describing the package on its own terms; FS-009 also keeps the two on the demo and the tests. "Article" means an article of `CONSTITUTION.md`, and a tie-break one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's. An old specification's Clarifications, questions and answers from its `spec.md`, sit under the topic they settle. What the code does now, where it differs, is in "Where the code differs" at the end.

## A package shaped for no adopter

From 001.

### Clarifications, session 2026-09-26

- Q: Does "name no other project as its host or consumer" cover the shared CI and toolchain repository, `django-mvp/shared`? → A: No. It supplies the CI workflows, the pre-commit configuration and the development toolchain. It neither hosts nor consumes this package, so references to it stay.
- Q: Does the CHANGELOG keep "migrated from django-mvp" as provenance for the first components? → A: No. Nothing has been released, so the Unreleased section describes what the package ships. Where a component came from tells a reader of this package nothing. Comparisons with another package's version of a component are restated as plain facts about this one.
- Q: The issue lists six documents. Do the demo and the tests also stop naming django-mvp? → A: Yes. Constitution Article XI covers the demo, the tests and the dependency list, and the test settings can't import django-mvp's configuration once it isn't installed. Sample text in a test (a `pip install django-mvp` code line) becomes a neutral command.

### What counts as naming a host or consumer

`django-mvp/shared` and its `mvp-shared` bundle provide CI workflows, pre-commit configuration and the dev toolchain. They are tooling sources, not hosts or consumers, and replacing them is a separate concern. References to them stay. Everything else naming django-mvp or daisy-cotton-blocks goes, including CHANGELOG provenance ("migrated from django-mvp"), since nothing has been released and the Unreleased section describes what the package ships.

django-easy-icons stays in ADR 0001 as an example of an override a project might install. It illustrates the extension point and doesn't claim to host or consume the package.

### Demo and tests are in scope too

The issue lists six documents. Article XI names the demo, the tests and the dependency list as well, and the test settings currently import django-mvp's configuration from the demo settings, so dropping the dependency forces the change anyway.

## Attribute names

From 003.

### Clarifications, session 2026-09-26

- Q: How are direction modifiers named? → A: With daisyUI's direction word as the attribute (`horizontal` on menu, `vertical` on steps). Each takes either a boolean or a breakpoint name, the way `divider` already takes `vertical`.

From 004.

### Clarifications, session 2026-09-26

- Q: How are direction, placement and open state named across components? → A: Direction is two boolean attributes named as daisyUI names the modifiers (`horizontal`, `vertical`), each also taking a breakpoint name for the responsive form, because daisyUI's own responsive pattern puts both on one element. Placement is `placement`, daisyUI's own name for that modifier category, used by every component that has placement modifiers. The drawer's `drawer-open` is a boolean `open` that also takes a breakpoint.

### `placement` for placement

daisyUI groups `divider-start`, `drawer-end`, `footer-center`, `indicator-*` and `stack-*` as
placement modifiers, and Article XIII takes attribute names from daisyUI's own vocabulary, so the
attribute is `placement`. The same name is used by every component that has placement modifiers,
including `modal` and `dropdown` in the action components, which replaces the `position` attribute
`divider` and `modal` carry today. Values are daisyUI's own suffixes, so `placement="end"` gives
`drawer-end`.

The indicator is the one place with two placement axes. Its `placement` takes up to two values
separated by a space (`"bottom start"`), one per axis, which keeps one attribute name for one idea.

### Direction as two booleans that also take a breakpoint

daisyUI's documented responsive pattern is `join-vertical lg:join-horizontal`, both modifiers on
one element. A single `direction` attribute could not express that without a second attribute for
the breakpoint. Two booleans named as daisyUI names the modifiers can: `vertical horizontal="lg"`.
The existing `divider` already accepts a breakpoint name on a boolean through the package's
`responsive` helper, so this extends an established pattern rather than inventing one.

From 005.

### Clarifications, session 2026-09-26

- Q: What are the dropdown's placement and the modal's position called? → A: `placement`, daisyUI's own name for both class groups. It replaces the dropdown's `valign` and `halign` and the modal's `position`. A dropdown takes one side and one alignment together, for example `placement="top end"`.

### `placement` replaces `valign`, `halign` and `position`

daisyUI calls both class groups "placement". Article XIII asks for daisyUI's name where it has one. Two attributes for one daisyUI concept would also go against tie-break 3. The dropdown takes a side and an alignment in one value, for example `placement="top end"`, because daisyUI's examples combine one of each.

From 006.

### Clarifications, session 2026-09-26

- Q: How are responsive direction changes written, such as a stat group that stacks on small screens? → A: The way the menu does it in the navigation components: `vertical` or `horizontal` as a boolean applies the class, and a breakpoint value such as `horizontal="lg"` applies it from that breakpoint. The card's `side` works the same way.

### Responsive modifiers take a breakpoint value

daisyUI shows `sm:card-side`, `lg:stats-horizontal` and `md:timeline-horizontal` as the usual responsive patterns. The navigation components already let `horizontal` take either a boolean or a breakpoint for the menu. Reusing that convention means one pattern to learn across the package.

From 008.

### Clarifications, session 2026-09-26

- Q: Loading, radial progress and skeleton have no daisyUI colour classes. Do they take `variant`? → A: No. Article XIII reserves `variant` for daisyUI's colour modifier, and these components have none. daisyUI colours them with text or background utilities, which pass through `class`.
- Q: What gives loading, progress and radial progress an accessible name? → A: A `label` attribute, the name the swap already uses for an accessible name. Loading defaults to the translatable "Loading". Progress and radial progress have no default, and the documentation says to give one.

### No `variant` on loading, radial progress or skeleton

daisyUI defines no colour classes for these three and colours them with text or background utilities instead. Article XIII defines `variant` as the selector for daisyUI's colour modifier, so a `variant` here would have to invent classes, which FR-003 forbids, or map to utilities, which is a parallel vocabulary tie-break 1 rules out. Callers pass `text-primary` and similar through `class`.

### `label` is the accessible-name attribute

Loading, progress and radial progress convey state only visually, so each needs a name. The swap in the action group already calls its accessible-name attribute `label`, and Article XIII says to reuse an existing name for the same idea. Loading can default to "Loading" because that is always true. A progress bar's meaning depends on the task, so it has no default and the documentation asks for one.

## Where `class` and the other attributes go

From 003.

### Clarifications, session 2026-09-26

- Q: Where do extra attributes go on list items such as menu and breadcrumb items? → A: To the item's root element, as the constitution requires. A caller who needs full control of the link inside writes it in the item's slot. *Reversed for the menu item on 2026-10-05 (issue #120): its `class` and undeclared attributes go to its link or button. See `decisions.md`.*

### Attributes on list items go to the item's root

The constitution sends everything a component does not declare to its root element. For breadcrumb and step items that root is the `<li>`, not the link inside it. Attributes meant for the link (`target`, `hx-*`) are written on a link in the item's slot. The alternative, treating the inner link as the root, would carve an exception into the constitution for one family of components.

**Reversed for the menu item on 2026-10-05 (issue #120).** `<c-menu.item>` sends `class` and its undeclared attributes to its link or button, and its `<li>` takes none. Two things changed the answer. The workaround above never worked for the menu item: its slot renders inside the item's own `<a>` or `<button>`, so a link written there comes out nested inside another interactive element, which is invalid HTML. And daisyUI's menu markup puts everything a caller configures on the link or button: `target`, htmx attributes, a submitting button, the collapsed sidebar's tooltip. The README's first tie-break, following daisyUI, decides it. A project that needs a class on the list item writes the `<li>` by hand. Breadcrumb and step items are unchanged.

From 004.

### D5 — `role` is declared where a component sets one

`divider` and `join` set a role by default. An undeclared caller `role` would reach the element
a second time through `{{ attrs }}`, and the browser keeps the first, so the caller could never
override it. Declaring `role` in `<c-vars>` removes it from `{{ attrs }}` and the template writes
exactly one (research R6, Edge Cases).

**ADR:** none — the same mechanism the package already uses for `class`.

From 005.

### Clarifications, session 2026-09-26

- Q: Which element receives `class` and pass-through attributes when a component has an inner surface (the dropdown panel, the modal box, the swap checkbox)? → A: The root element, per Article XIII. The dropdown panel and the modal box accept extra classes through `content_class`, the name the dropdown already uses for its panel.

### `content_class` for inner surfaces

Article XIII sends `class` to the root element. The modal box and the dropdown panel are inner elements that callers regularly need to size or style. The dropdown already calls this attribute `content_class`. Article XIII says to reuse an existing name for the same idea before coining one, so the modal uses it too.

From 006.

### Clarifications, session 2026-09-26

- Q: What is the extra-classes attribute for an inner element called? → A: `content_class`, the name the dropdown and modal use for their inner surface. It applies to the card's body, the avatar's image frame and the table's `<table>`. The card's `body_class` becomes `content_class`.

### `content_class` names every inner surface

Article XIII sends `class` to the root. The card body, the avatar frame and the table are inner elements callers regularly need to style. The dropdown and modal already call this attribute `content_class`, and Article XIII says to reuse an existing name for the same idea before coining one. The card's `body_class` is renamed to match.

### The card and avatar group drop their built-in utility classes

The card always emitted `bg-base-100 shadow-sm`, and the avatar group computed a `-space-x-*` class from `size`. A component cannot take away a class it always adds, and Tailwind gives no reliable winner between two conflicting utilities on one element. Built-in utilities therefore block the caller from choosing their own. daisyUI's `card` and `avatar-group` classes stand alone, and its examples add the surface and the overlap as utilities, which is what callers now do through `class`.

The avatar group's computed class was also built by joining strings, which Tailwind cannot detect when it scans templates.

## Defaults for every declared name

From 004.

### D9 — Declared names default to empty

Design review SPEC-001. A name declared in `<c-vars>` with no default falls through to the page's
template context when the caller leaves it out, so a view with `role`, `title` or `text` in its
context rewrote the divider's separator role, the join's group role and the footer group's name
in a probe. Every declared name except `class` gets `=""`, the pattern `card/index.html` already
uses for `title`. `class` is declared with `class:merge`, holding the component's base classes,
so Cotton merges the caller's classes in and never reads an enclosing component's `class`.

**ADR:** none — the repository's existing pattern applied to this feature's templates.

### D12 — Changes made directly in the final pass

Three changes, each small enough that handing it off would have cost more than the edit.

- `drawer`'s `side` and `indicator`'s `items` slots are declared with empty defaults. A named slot
  that is not declared reads a page variable of the same name when the caller gives no slot, so a
  list view's `items` rendered inside every indicator on the page. The slot still wins when given,
  the pattern 003 uses for the navbar's sections (FS-003). Tests for both directions.
- `tests/test_semantic_palette.py` reads every component template for a literal Tailwind shade,
  `white`/`black` or a hex value (SC-005, Article XII). It fails on the phone mockup as it stood on
  main.
- `mask.html` computes its shape and half classes once, through `{% variation … as … %}`, instead of
  repeating both calls in each branch.

**ADR:** none — local fixes inside this feature's templates and tests.

### D13 — Code review applied

One code review, correctness and spec lens, verdict approve with six low findings, all verified. Fixed
directly, each a line or two:

- LAY-001: a test that the mask's container branch merges `class` and passes attributes.
- LAY-002: `mockup.code` declares `tabindex` with a default of `0`, so a caller's value replaces it
  once instead of producing a duplicate attribute.
- LAY-003: the CHANGELOG says what a project writes to keep the old phone and window layouts, and
  that `mockup.browser` now wraps its content in a `<div>`.
- LAY-004: the `side` and `items` descriptions say an attribute of the same name replaces the slot.
- LAY-005: the literal-colour check's docstring puts an embedded image's own pixels out of scope,
  which covers the mask example's inline SVG placeholder.

LAY-006 (`class` still has no default, so a page variable named `class` reaches the root) applies to
every component in the package, not only this feature's, and belongs in its own change.

**ADR:** none — a record of review dispositions.

From 005.

### D6 — `class` gets a default too

Design review SPEC-001. Cotton pushes an enclosing component's attributes, its declared `class`
included, into the context its inner components render in. A name declared with no default then
reads that value. On main, `<c-dropdown class="mt-4">` puts `mt-4` on the wrapper and on the
trigger button. For the FAB this would move the trigger away from its actions whenever a project
positions the FAB with a class. Every template this feature touches declares `class` with a
default, its base classes in `class:merge="…"`, and the dropdown and FAB tests assert the
component's `class` is absent from the default trigger.

**ADR:** none — the default-value pattern already used for every other declared name.

## Breakpoints

From 004.

### D10 — `responsive` accepts only daisyUI's breakpoints

Design review SPEC-004. FR-004 says a value daisyUI does not define emits no modifier class. The
`responsive` tag prefixed any string, so `horizontal="true"` gave `true:join-horizontal`. It now
returns nothing for a string that is not `sm`, `md`, `lg`, `xl` or `2xl`. `divider` is its only
caller on main.

**ADR:** none — a validation fix inside one helper.

### D11 — Design review applied

One design review, three lenses, verdict approve with no critical or high findings.

- SPEC-001 → D9. SPEC-002 → the mockups keep daisyUI's content wrapper `<div>`. SPEC-004 → D10.
  ARCH-001 → the drawer's `@trigger` is the opener and the page example no longer repeats it.
  SPEC-005 → T017 reads the indicator example through the gallery's parser.
- SPEC-003 (spec against tool) → D8 states the gap for the drawer's `open`, which goes to the maintainer
  when the work is shown to him.
- ACC-001 (voice control and the toggle's name) → recorded in D4 for when the work is shown to the maintainer.
- ARCH-002 (classes built at render time are invisible to a project's own Tailwind build, and the
  CDN build has no `2xl:` variants) predates this feature: `divider` and `button` already build
  classes this way. Not in scope here.

**ADR:** none — a record of review dispositions.

## No script of its own

From 003.

### D10 — Changes made directly in the final pass

After the three build batches, four small changes were made directly, each a few lines with no design content:

- `tests/test_navigation_markup.py` checks every navigation template's source for a `<script>` element or an inline event handler (SC-005). The batches had checked this by reading the templates, not with a test.
- The steps example uses `bi bi-gift`, from the icon font the demo now loads, so the icon shows in the gallery.
- The tabs example is a button set, the shape the root's default `tablist` role is valid for. Link tabs are shown on the tab's own page and need `links` on the root.
- The megamenu's description names the id its example items point at, so the preview opens.

The branch was rebased on main after pull request #100 merged. The one conflict, `link.html`'s `variant` annotation, kept main's wording.

**ADR:** none — fixes made directly inside this feature.

From 006.

### D6 — Changes made directly in the final pass

Four changes, each small enough that handing it off would have cost more than the edit.

- One test module, `tests/test_content_display_no_script.py`, renders every component in this group from a caller's string with its slots and modifiers filled and asserts there is no `<script>` and no `on*=` attribute (SC-003). The stories had each left this check out. It fails when an `onclick` is added to one template.
- `collapse.html`, `accordion.html` and `timeline/item.html` no longer load the `daisy_cotton` tag library, which none of them uses.
- The README's component count is 32 (21 before this feature, 11 added). It had read 29.
- The roadmap's data display item names the components that now exist.

Every acceptance scenario that rendered markup can show has a test. The scenarios that need a browser (keyboard operation, the accordion's one-open-at-a-time behaviour, the table's scrolling, the timeline's connector, the gallery entries) are checked in the accessibility run.

**ADR:** none — local edits inside this feature.

## Translation

From 007.

### D8 — How the carousel's translation test works

`{% trans "carousel" %}` does not call `django.utils.translation.gettext` directly: `TranslateNode.render` marks the filter expression for translation and resolves it, and `FilterExpression.resolve` (`django/template/base.py`) calls `gettext_lazy`, imported by name into that module at import time. Patching `django.utils.translation.gettext` therefore does nothing — the lazy wrapper already closed over the real function. `tests/test_carousel.py::TestCarouselTranslation` patches `django.template.base.gettext_lazy` itself, which is the name `FilterExpression.resolve` actually looks up at call time, with a function returning a marked string (`"[t]carousel[/t]"`), no `.po`/`.mo` catalog involved. Verified by mutation: hard-coding `aria-roledescription="carousel"` in the template makes the test fail on the unmarked string, then the template was reverted.

**ADR:** none — a testing technique, not a design choice; recorded so later stories' no-script/translation tests don't rediscover it.

## Template file names

From 007.

### D10 — The hover gallery's template file is `hover_gallery.html`, not `hover-gallery.html`

`COTTON_SNAKE_CASED_NAMES` is unset (default `True`), so django-cotton resolves `<c-hover-gallery>` by
replacing `-` with `_` in the tag name before looking up the template: `cotton/hover_gallery.html`, falling
back to `cotton/hover_gallery/index.html`. A file named `hover-gallery.html` never resolves. Verified: the
new tests failed with `TemplateDoesNotExist: cotton/hover_gallery/index.html` against the hyphenated
filename, and passed once renamed to the underscore form.

**ADR:** none — a fixed behaviour of the templating library already in use, not a design choice.

## Where the code differs

What the sections above describe that the code on `main` no longer does, checked against the templates in `daisy_cotton/templates/cotton/` and the tests in `tests/`.

### A package shaped for no adopter

- **The CHANGELOG has released sections now** (001's clarification: "Nothing has been released, so the Unreleased section describes what the package ships"). `v0.1.0` was released on 2026-09-29, and what was then the Unreleased section is its entry in `CHANGELOG.md`, followed by `v0.1.1` to `v0.4.0`. No entry names another project as a source of a component, and nothing in `daisy_cotton/`, `tests/`, `demo/`, `docs/`, `README.md`, `CONTEXT.md`, `AGENTS.md` or `pyproject.toml` names a host or consumer of the package. `django-mvp/shared` and its `mvp-shared` bundle are still named as the source of the CI workflows and the development toolchain (`AGENTS.md`, `pyproject.toml`), as 001 allowed.

### What a component reads from its caller and from the page

- **Not every declared name has a default** (004's research R5 and D9, 005's research R5 and D6, 006's research R3, 007's research R5 and 008's research R6: "every name this feature declares gets a default"). That holds for the components those specifications built. Twenty templates, the navigation group 003 built before the rule and three others, still declare names with no default: `breadcrumbs/index.html` (`items`, `aria-label`), `breadcrumbs/item.html` (`text`, `class`, `href`), `dock/index.html` (`size`, `aria-label`), `dock/item.html` (`icon`, `label`, `class`), `footer/nav.html` (`class`), `icon.html` (`name`, `class`), `link.html` (`text`, `variant`, `hover`), `megamenu/index.html` (`id`, `wide`, `full`, `size`, `aria-label`), `megamenu/item.html` (`megamenu`, `key`, `text`, `class`), `menu/divider.html` (`class`), `menu/index.html` (`size`, `horizontal`, `paged`), `menu/item.html` (`text`, `icon`, `class`, `aria-label`), `menu/submenu.html` (`text`, `icon`, `class`), `menu/title.html` (`text`), `mockup/code/line.html` (`class`), `navbar.html` (`aria-label`), `steps/index.html` (`vertical`, `horizontal`), `steps/step.html` (`text`, `variant`, `icon`), `tabs/index.html` (`size`, `box`, `border`, `lift`, `placement`) and `tabs/tab.html` (`text`). Rendered on a page whose context holds `href`, `icon`, `text` or `class`, `<c-breadcrumbs.item text="Home" />` becomes a link to that `href`, `<c-menu.item>` and `<c-dock.item>` draw that icon, `<c-menu.item href="/a" />` shows that text, and `<c-menu.divider />`, `<c-footer.nav>`, `<c-mockup.code.line>` and `<c-megamenu.item>` take that class. `icon.html` declares its two names as `docs/adr/0001-icon-is-an-extension-point.md` quotes them; every component that draws an icon ends the call with `only`, so only a `<c-icon>` written directly on a page reads the page's `class`.
- **`card/index.html` declares `title=""` on line 17** (004's research R5: line 12).

### Declaring a name takes it out of the pass-through

- **`form/field.html` no longer exists** (003's research R2). `form.field` was removed when the form controls were rebuilt (FS-007). Cotton still exposes a hyphenated attribute under its underscored name: `card/index.html` declares `image-full`, `table.html` declares `pin-rows` and `pin-cols`, and `tests/test_declared_attributes.py` (`spellings = {name, name.replace("-", "_")}`) accepts either spelling.
- **The breadcrumbs declare `aria-label`** (003's research R2: "That is the case for `breadcrumbs` today"). `breadcrumbs/index.html` declares it, so a caller's name replaces the translated default once (`tests/test_breadcrumbs_href_attribute.py`, `test_caller_aria_label_replaces_the_default_once`). It has no default, so it is one of the names in the first entry above.
- **django-cotton 2.9 or later is required** (006's research R2 probed Cotton 2.6.1; 008's research R4, 2.7.2). `pyproject.toml` asks for `django-cotton>=2.9` (`CHANGELOG.md`, v0.3.0).

### The values Cotton hands a component, and the shared template tags

- **`form.field` is gone** (009's research R4: "as `form.field` did"). `form/fieldset.html` tells a string of errors from a list the same way.
- **The menu does not call `unique_id`** (010's research R4: "already generates ids (`dropdown`, `menu`, `table`)"). The tag's callers are `dropdown/index.html`, `table.html`, `form/rating.html` and `form/filter.html`. `count_range`, `filter_options`, `rating_items` and `checked_value`, the tags 010 added, are in `daisy_cotton/templatetags/daisy_cotton.py` beside `variation`, `responsive`, `one_of` and `unique_id` (FS-007).

### Where `class` and the other attributes go

- **Named inner parts take `<part>_class`** (005's and 006's `content_class` for "every inner surface"). `content_class` is the extra-classes attribute of the one inner surface on `card`, `table`, `avatar`, `modal`, `dropdown` and `text_rotate`. A component with more than one inner part a caller styles names each attribute after its part: `drawer`'s `side_class` (`CHANGELOG.md`, v0.1.2), `navbar`'s `start_class`, `center_class` and `end_class`, `hero`'s `overlay_class` (v0.4.0), and `input_class` on `swap` and `form.otp`.

### Defaults for every declared name

- **`class:merge` holds the base classes package-wide** (004's D9 and D13, LAY-006; 005's D6). `CHANGELOG.md` v0.3.0 moved every component's fixed base classes into `class:merge`, and the caller's classes now come straight after the base class and before the classes attributes add (`<c-badge variant="primary" class="ml-2">` gets `badge ml-2 badge-primary`; `CONTRIBUTING.md`, "A component's own classes"). 72 of the 83 templates declare it. `form/label.html` declares `class=""`, `accordion.html` declares no `class` and passes the caller's to `<c-collapse>`, and the nine templates named with a bare `class` in "What a component reads from its caller and from the page", above, still read a page's `class`.

### Breakpoints

- **Eleven templates call `responsive`** (004's D10: "`divider` is its only caller on main"). It still returns nothing for a string that is not `sm`, `md`, `lg`, `xl` or `2xl` (`daisy_cotton/templatetags/daisy_cotton.py`, `responsive`, `BREAKPOINTS`; `tests/test_templatetags/test_daisy_cotton.py::TestResponsive`).
- **Classes built while a template renders are still not found by a project's own build** (004's D11, ARCH-002). `variation` and `responsive` build their classes at render time in 38 and 11 templates. This is open as https://github.com/django-mvp/daisy-cotton/issues/119.

### No script of its own

- **The README counts eighty-three components** (006's D6: 32). Every component group has a no-script check: `tests/test_navigation_markup.py` (the template source), `tests/test_render_all.py::TestActionComponentsShipNoScript`, `tests/test_content_display_no_script.py`, `tests/test_animated_display_no_script.py`, `tests/test_feedback_no_script.py`, `tests/test_form_controls.py::TestFormControlsNoScript`, `tests/test_specialised_inputs.py::TestSpecialisedInputsNoScript`, and a `test_no_script_or_event_handler` in each layout and mockup component's test module.
