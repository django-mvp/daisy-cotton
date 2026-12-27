# FS-004 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/decisions.md (the opening; "`placement` for placement"; "Direction as two booleans that also take a breakpoint"; "Divider's `vertical` is reversed"; "Unlabelled divider is a separator, labelled divider is not"; "Footer titles are not headings"; "Mask renders an image or a container"; "Hero is the container only"; "Drawer opener is a part component"; D1; D4 to D10; D14; D11, D12 and D13 whole, which also stay in FS-008. The four decisions about the mockups alone, "Code mockup lines have no default prefix", "Mockups lose their imposed layout and literal colours", D2 and D3, are FS-008's)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/spec.md (its Clarifications, session 2026-09-26, all five questions and answers)

Each section below keeps its own numbers. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to old specification 004 (layout components, written for issue #13), which is now FS-004 for layout and FS-008 for mockups; this folder holds its layout share. "US1 scenario 5" is 004's user story 1, scenario 5. A T-number names a task in 004's task list, and a code such as SPEC-001, ARCH-001, ACC-001 or LAY-001 a finding of the review the decision records. A file the text names on its own (`plan.md`, `spec.md`) belonged to 004's folder. FS-003 is the navigation components, the same number then and now, so "FS-003 research R1" is section R1 of FS-003's research and "its D9" a decision in FS-003's decisions; "003's plan" is that old specification's `plan.md`, which is not carried over. An "Article" is an article of `CONSTITUTION.md`. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), and #101 the pull request for the navigation components (FS-003). "Main" means the main branch as it stood when the text was written. Roadmap items are not cited here: an "R" followed by a number is always a section of research. Sections that also bear on the mockups are kept whole; the mockups themselves are FS-008. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 004.

Ambiguities in issue #13 resolved while writing the specification, with the reasoning behind each.

Clarifications, session 2026-09-26, are each placed under their topic below, in the words the spec recorded them in.

## Placement, direction and breakpoints

From 004. The clarification and the first two decisions also settle the vocabulary every component follows, and are carried in FS-001's decisions too.

Clarification, session 2026-09-26:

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

### D7 — The indicator's `placement` is a select of the nine corners

`placement` takes up to two words, one per axis. Article XV types a fixed-value prop as
`select[…]`, and the variants matrix then shows every option. The list is the nine combinations of
`top`/`middle`/`bottom` with `start`/`center`/`end`, which is every position daisyUI can place an
item. Single words still work when written by hand, since each word is validated on its own.

**ADR:** none — an annotation choice for one prop.

### D10 — `responsive` accepts only daisyUI's breakpoints

Design review SPEC-004. FR-004 says a value daisyUI does not define emits no modifier class. The
`responsive` tag prefixed any string, so `horizontal="true"` gave `true:join-horizontal`. It now
returns nothing for a string that is not `sm`, `md`, `lg`, `xl` or `2xl`. `divider` is its only
caller on main.

**ADR:** none — a validation fix inside one helper.

## The divider

From 004.

Clarification, session 2026-09-26:

- Q: The divider's `vertical` attribute currently emits `divider-horizontal`. Keep it, or follow daisyUI's names? → A: Follow daisyUI. `horizontal` emits `divider-horizontal` and `vertical` emits `divider-vertical`. This reverses the meaning of `vertical` for existing callers, which is acceptable before 0.1.0 and goes in the CHANGELOG.

### Divider's `vertical` is reversed

The current `vertical` emits `divider-horizontal`. It named the layout the divider sits in rather
than the modifier it emits. Keeping it would leave `divider` as the one component whose direction
attributes mean the opposite of daisyUI's classes. The package is unreleased, so the break costs
nothing now and a lot later. The divider's `label` variable, which was read but never declared,
becomes a declared `text` attribute, the name `button` already uses for its text.

### Unlabelled divider is a separator, labelled divider is not

The ARIA `separator` role makes its children presentational, so a labelled divider with that role
would hide its label from screen readers. An unlabelled divider takes the role, and a labelled one
keeps its text readable instead.

## The drawer

From 004.

### Drawer opener is a part component

daisyUI opens a drawer with a `<label for="…" class="drawer-button">`. Callers would otherwise
hand-write that label and keep its `for` in step with the drawer's id, so `drawer.button` emits it.
It can sit anywhere on the page, because `for` works across the document.

### D4 — The drawer opener is a `<label class="btn drawer-button">`

daisyUI draws the keyboard focus ring on `label.drawer-button` inside `.drawer-content` while the
hidden toggle has focus (research R2), so the opener must be a `<label>`, and a `<button>` would
never show focus. daisyUI's documented opener is `btn drawer-button`, so `btn` is emitted too and
a caller restyles it through `class` (`btn-primary`, `btn-ghost btn-square`). The opener gets no
`role` or `tabindex`: the toggle is the Tab stop, as 003's plan rules for the dock's drawer toggle.

Trade-off carried to the pull request's review: because the package names the toggle itself (FR-006,
FR-012), a voice-control user who says the opener's visible text may not reach it, since an
`aria-label` takes precedence over the opener's `<label>` text. The spec asks for the package's
name, so it stays.

**ADR:** none — follows daisyUI's documented markup, nothing cross-cutting.

### D14 — The overlay's name is visually hidden text, not `aria-label`

The accessibility run found `aria-prohibited-attr` (serious) on the open drawer: ARIA does not allow
`aria-label` on a `<label>`, which has no role that takes a name. daisyUI's documented markup has
the same fault. The overlay now holds `<span class="sr-only">Close sidebar</span>`, translatable,
which a screen reader reads and axe accepts. FR-012 asks for the overlay to be named; this is the
closest valid form, since the overlay is a pointer target and keyboard users close the drawer from
the toggle.

**ADR:** none — a markup correction inside one template.

## The footer

From 004.

### Footer titles are not headings

daisyUI's examples use `<h6 class="footer-title">`. An `h6` on a page without `h2` to `h5` breaks
the heading outline, and the component cannot know the page's heading levels. Each group's title
names its `<nav>` landmark instead, which is what makes several footer navs distinguishable to a
screen reader.

### D6 — A footer group is named by `aria-label`, not `aria-labelledby`

`aria-labelledby` needs an id on the title, and the template has nothing unique to build one from:
two footers on a page, or two groups with the same title, would collide. `aria-label="{{ title }}"`
names the landmark with the same text the title shows (scenario 3).

**ADR:** none — local to one template.

## The join

From 004.

Clarification, session 2026-09-26:

- Q: Does `join` need a `join.item` part? → A: No. daisyUI needs `join-item` on the control itself, and a wrapper element would break the styling. Callers pass `class="join-item"` to each child, which every component here accepts.

## The mask

From 004.

Clarification, session 2026-09-26:

- Q: A mask has fourteen mutually exclusive shapes. Fourteen booleans, or one attribute? → A: One attribute, `shape`, the word daisyUI uses for what a mask does. The shapes exclude each other the way colours do, and several names (`hexagon-2`, `triangle-3`) would make awkward attribute names.

### Mask renders an image or a container

daisyUI applies the mask class straight to the `<img>`, which is the common case, so `src` gives an
`<img>`. Without `src` the mask wraps slotted content, which covers video, SVG or a styled block.
`alt` is always emitted, empty when not given, because an image without the attribute makes a
screen reader read out its filename.

## The hero

From 004.

Clarification, session 2026-09-26:

- Q: The README says heroes are not shipped, yet the issue asks for a hero. → A: `hero` ships as daisyUI's container (`hero`, `hero-content`, `hero-overlay`), which is a daisyUI component under G1. Composed hero sections, with a heading, copy and calls to action, stay with the project. The README line is reworded to say so.

### Hero is the container only

The README's scope section says heroes are not shipped, meaning composed page sections. daisyUI's
`hero` is a component in its own right (G1) and the issue asks for it, so the container ships and
the README is reworded to draw the line where it actually lies. No `image` attribute is added. A
background image goes in the caller's `style`, as in daisyUI's own examples, so the component
gains no attribute it does not need.

## The gallery's examples

From 004.

### D8 — Responsive examples live in the drawer's page example

The gallery 1.0.0 cannot set a boolean attribute to a breakpoint from its controls, and it renders
no sample values (research R3). The only place it shows a caller's markup verbatim is a slot's
default content. The drawer's page slot is a whole page, which is where a responsive layout
naturally sits and is SC-006's page. It holds daisyUI's responsive divider pattern
(`<c-divider horizontal="sm">` between two columns that stack below `sm`), a
`<c-join vertical horizontal="sm">` and a `<c-footer vertical horizontal="sm">`. Each prop that accepts a breakpoint says so in its description.

**Falls short of FR-008 for the drawer's own `open`.** The drawer being previewed cannot give
itself `open="lg"` from its own slot, and the gallery has no control that can. Its description
documents the breakpoint form. This goes to the maintainer when the pull request is reviewed.

**Revisit if:** a gallery release lets a boolean control take a value, or renders `example:`.

**ADR:** none — a workaround for one tool version, recorded here and in research R3.

## Roles, defaults and the page's context

From 004. Both decisions also settle a convention for every component, and are carried in FS-001's decisions too.

### D5 — `role` is declared where a component sets one

`divider` and `join` set a role by default. An undeclared caller `role` would reach the element
a second time through `{{ attrs }}`, and the browser keeps the first, so the caller could never
override it. Declaring `role` in `<c-vars>` removes it from `{{ attrs }}` and the template writes
exactly one (research R6, Edge Cases).

**ADR:** none — the same mechanism the package already uses for `class`.

### D9 — Declared names default to empty

Design review SPEC-001. A name declared in `<c-vars>` with no default falls through to the page's
template context when the caller leaves it out, so a view with `role`, `title` or `text` in its
context rewrote the divider's separator role, the join's group role and the footer group's name
in a probe. Every declared name except `class` gets `=""`, the pattern `card/index.html` already
uses for `title`. `class` is declared with `class:merge`, holding the component's base classes,
so Cotton merges the caller's classes in and never reads an enclosing component's `class`.

**ADR:** none — the repository's existing pattern applied to this feature's templates.

## Building and review

From 004. D11, D12 and D13 cover the mockups as well, and are carried whole in FS-008's decisions too.

### D1 — Built on main while the navigation components pull request is open

Pull request #101 (navigation components) is open and unmerged. This feature branches from main
and does not build on it. Both change the README's component count and list and append to the
CHANGELOG, so whichever merges second resolves those lines by hand. Neither touches the other's
templates.

**ADR:** none — a sequencing note for two branches, nothing later inherits it.

### D11 — Design review applied

One design review, from three angles, verdict approve with no critical or high findings.

- SPEC-001 → D9. SPEC-002 → the mockups keep daisyUI's content wrapper `<div>`. SPEC-004 → D10.
  ARCH-001 → the drawer's `@trigger` is the opener and the page example no longer repeats it.
  SPEC-005 → T017 reads the indicator example through the gallery's parser.
- SPEC-003 (spec against tool) → D8 states the gap for the drawer's `open`, which goes to the maintainer
  when the pull request is reviewed.
- ACC-001 (voice control and the toggle's name) → recorded in D4 for the pull request's review.
- ARCH-002 (classes built at render time are invisible to a project's own Tailwind build, and the
  CDN build has no `2xl:` variants) predates this feature: `divider` and `button` already build
  classes this way. Not in scope here.

**ADR:** none — a record of review dispositions.

### D12 — Changes made directly while finishing the build

Three changes, each small enough to make directly rather than send back for another implementation pass.

- `drawer`'s `side` and `indicator`'s `items` slots are declared with empty defaults. A named slot
  that is not declared reads a page variable of the same name when the caller gives no slot, so a
  list view's `items` rendered inside every indicator on the page. The slot still wins when given,
  the pattern FS-003 uses for the navbar's sections. Tests for both directions.
- `tests/test_semantic_palette.py` reads every component template for a literal Tailwind shade,
  `white`/`black` or a hex value (SC-005, Article XII). It fails on the phone mockup as it stood on
  main.
- `mask.html` computes its shape and half classes once, through `{% variation … as … %}`, instead of
  repeating both calls in each branch.

**ADR:** none — local fixes inside this feature's templates and tests.

### D13 — Code review applied

One code review, for correctness and against the spec, verdict approve with six low findings, all verified. Fixed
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

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### The drawer

- **The drawer takes `side_class`**, which no part of 004 names. It adds classes to the `drawer-side` element the component writes itself, so daisyUI's sidebar that collapses to icons can put `is-drawer-close:overflow-visible` there and keep tooltips on the icon rail from being clipped (`daisy_cotton/templates/cotton/drawer/index.html`, the `side_class` declaration and the `drawer-side` element; CHANGELOG v0.1.2, Added; https://github.com/django-mvp/daisy-cotton/issues/122; `tests/test_drawer.py::TestDrawerSideClass`).
- **The dock's drawer toggle no longer carries `role="button" tabindex="0"`** (R2: "On main the dock toggle still carries `role="button" tabindex="0"`"). The navigation components removed both when they were merged (CHANGELOG v0.1.0, the `dock` entry), so the dock's toggle and `drawer.button` follow the same rule: the drawer's checkbox is the Tab stop. The dock is FS-003.
- **The drawer's own `open` still cannot be set to a breakpoint from the gallery** (D8, "Falls short of FR-008 for the drawer's own `open`"). `open` is annotated `boolean` (`drawer/index.html`, the `@prop open` line), so the gallery offers a switch for the bare attribute only, and the description documents the breakpoint form.

### Breakpoint attributes in the gallery

- **The divider's `horizontal` and `vertical` are annotated as a choice of breakpoint; the footer's and the join's are still `boolean`** (R3, D8: "Each prop that accepts a breakpoint says so in its description"). `divider.html` types both `select['sm','md','lg','xl','2xl']`, so the gallery offers the breakpoints, and each description says the bare attribute is the one form the select cannot set (CHANGELOG v0.1.2, Fixed; https://github.com/django-mvp/daisy-cotton/issues/123, which cites Article XV's rule that a prop taking one of a fixed set of values is typed `select`). `footer/index.html` and `join.html` type theirs `boolean` with "Accepts a breakpoint such as … to apply it from that width up" in the description, as D8 left them, so their gallery entries show only the bare form.

### The footer

- **`footer.nav` declares `class` with no default** (D9: "`class` is declared with `class:merge`, holding the component's base classes, so Cotton merges the caller's classes in and never reads an enclosing component's `class`"; D13, LAY-006). `daisy_cotton/templates/cotton/footer/nav.html` declares `<c-vars title="" class />`, and its `<nav>` has no base class, so a group given no `class` takes a variable named `class` from the page's context. The footer itself declares `class:merge="footer"` and is not affected. Its other declared name, `title`, has an empty default, guarded by `tests/test_footer.py::TestFooterIgnoresPageContext::test_nav_ignores_the_pages_title`.

### The indicator

- **`placement` accepts more than one word per axis** (004's FR-019: "up to one horizontal placement (`start`, `center`, `end`) and one vertical placement (`top`, `middle`, `bottom`)"). `indicator/item.html` splits the value on spaces and checks each word on its own against all six, so `placement="top bottom"` writes both `indicator-top` and `indicator-bottom`. The annotation offers only the nine valid pairs (D7), and CHANGELOG v0.1.0 describes `placement` as one or two words, each checked on its own.

### The hero

- **The hero takes `overlay_class`**, which none of the decisions above records (004's spec was updated for it: US6 scenario 4 and FR-020). Its classes land on the `hero-overlay` element, and giving it draws the overlay without `overlay` (`daisy_cotton/templates/cotton/hero.html`; CHANGELOG v0.4.0, Added; https://github.com/django-mvp/daisy-cotton/issues/141; `tests/test_hero.py::TestHeroOverlayClass`). daisyUI's overlay has one fixed strength, and how much a background image needs dimming depends on the image.

### Evidence

- **The django-cotton line numbers in R5 and R6 refer to django-cotton 2.6.1**, the version the opening names. The package now requires django-cotton 2.9 or later (`pyproject.toml`, `dependencies`; CHANGELOG v0.4.0, Changed), and `card/index.html` declares `title=""` on line 17, not line 12.

### Browser checks

- **No test in the suite runs a browser** (R8; D14, "The accessibility run found …"). The keyboard path was checked once while building, by axe-core and a scripted keyboard walk of the drawer against the running gallery: Tab reaches the toggle, Space opens and closes it, and the opener shows an outline while the toggle has focus (R8). Nothing has checked opening the drawer from the opener or closing it from the overlay with a pointer. The suite asserts only the markup these depend on (`tests/test_drawer.py`). `.github/workflows/tests.yml` has no browser step.
