# FS-004: Page layout

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer gets daisyUI's layout components as Cotton components: `<c-drawer>` with its opener `<c-drawer.button>`, `<c-footer>` with its link groups `<c-footer.nav>`, `<c-divider>`, `<c-join>`, `<c-indicator>` with the items it pins, `<c-indicator.item>`, `<c-hero>`, `<c-mask>` and `<c-stack>`. They arrange and frame the host project's own content: a sidebar beside the page, a footer that closes it, a line between two sections, buttons and inputs that share their borders, a badge on a corner, a banner, an image cropped to a shape, a pile of cards. Each emits the markup and classes daisyUI documents, takes daisyUI's own names for its direction, placement and open modifiers, and ships no script: the drawer opens and closes through daisyUI's own checkbox toggle. The person using the page gets a sidebar they can open and close from the keyboard, with the drawer's own words named in their language; footer link groups that are navigation landmarks told apart by name; a divider announced as a separator unless it carries a label; joined items announced as one group; a pinned count read in words; and images never read out by their file name. The page sections a project builds from these components, such as a hero with its heading and call to action, stay the project's.

## User stories

### US-1 — A developer builds a page with a sidebar drawer — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-drawer id="nav">` with the page in its default slot and a sidebar in its `side` slot, **When** it renders, **Then** its root carries `drawer` and holds, in order, a `drawer-toggle` checkbox with id `nav`, the page inside `drawer-content`, and `drawer-side` holding a `drawer-overlay` label for `nav` followed by the sidebar; the root itself carries no id.
2. **Given** `<c-drawer.button drawer="nav">Open sidebar</c-drawer.button>`, **When** it renders, **Then** it is a `<label for="nav">` carrying `btn` and `drawer-button` around the text, with no `role` and no `tabindex`, and it opens the drawer wherever it sits on the page.
3. **Given** `open="lg"`, **When** the drawer renders, **Then** its root carries `lg:drawer-open`, so the sidebar stays open beside the page from the large breakpoint up; **Given** `open` with no value, **Then** it carries `drawer-open` at every width; **Given** a value that is not a breakpoint, **Then** it carries neither.
4. **Given** `placement="end"`, **When** the drawer renders, **Then** its root carries `drawer-end` and the sidebar sits on the end side.
5. **Given** `side_class="is-drawer-close:overflow-visible"`, **When** the drawer renders, **Then** those classes are on `drawer-side` and not on the root.
6. **Given** two drawers on one page with ids `a` and `b`, each with its own opener, **When** they render, **Then** each opener and each overlay points at its own drawer's checkbox, and no id appears twice.
7. **Given** the drawer's gallery entry, **When** a developer opens it, **Then** `id` is shown as required, the trigger is a `<c-drawer.button>` for `demo-drawer` placed in the page content, and the page example shows a divider, a join and a footer switching direction at the `sm` breakpoint.

### US-2 — A user opens and closes the sidebar from its opener or the overlay — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a drawer and a `<c-drawer.button>` for it, **When** the user activates the opener, **Then** the sidebar opens, and activating the opener again closes it.
2. **Given** an open sidebar over the page, **When** the user activates the overlay beside it, **Then** the sidebar closes.
3. **Given** two drawers on one page, **When** the user opens one, **Then** the other stays as it was.

### US-3 — A keyboard user opens and closes the sidebar, and hears its toggle and overlay named — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a drawer whose opener sits in its page content, **When** a keyboard user tabs to the drawer's toggle, **Then** the opener shows a visible focus ring, and Space opens and closes the sidebar.
2. **Given** a drawer, **When** a screen reader reaches its toggle, **Then** the toggle is announced as a checkbox named "Toggle sidebar", and the overlay's text reads "Close sidebar", each in the site's active language.
3. **Given** a page with an opener, **When** a keyboard user tabs through it, **Then** the opener is not a Tab stop of its own: the toggle is the one Tab stop for the drawer.

### US-4 — A developer ends a page with a footer — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-footer class="bg-base-200 p-10">` with content, **When** it renders, **Then** it is a `<footer>` carrying `footer` and the caller's classes, and any other attribute reaches it.
2. **Given** `horizontal="sm"`, **When** it renders, **Then** it carries `sm:footer-horizontal`; **Given** `vertical`, it carries `footer-vertical`; **Given** `vertical horizontal="sm"`, it carries both; **Given** `placement="center"`, it carries `footer-center`.
3. **Given** `<c-footer.nav title="Company">` with links, **When** it renders, **Then** it is a `<nav aria-label="Company">` holding a `<span class="footer-title">Company</span>` before the links.
4. **Given** a `<c-footer.nav>` with no `title`, **When** it renders, **Then** it has neither an `aria-label` nor a title.
5. **Given** free-form content such as a logo and a copyright line, beside `footer.nav` groups or with none, **When** the footer renders, **Then** that content passes through unchanged.
6. **Given** the footer's gallery entry, **When** a developer opens it, **Then** it shows a copyright line and two link groups.

### US-5 — A screen-reader user tells the footer's link groups apart by name — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a footer with groups titled "Company" and "Legal", **When** a screen reader lists the page's landmarks, **Then** it finds two navigation landmarks named "Company" and "Legal".
2. **Given** the same footer, **When** the page's headings are listed, **Then** the group titles add none.

### US-6 — A developer separates content with a divider — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-divider />`, **When** it renders, **Then** it is a `<div>` carrying `divider` and no direction class, a line between stacked content.
2. **Given** `horizontal`, **When** it renders, **Then** it carries `divider-horizontal`, a vertical line between side-by-side content; **Given** `vertical`, it carries `divider-vertical`; **Given** `horizontal="md"`, it carries `md:divider-horizontal`; **Given** a value that is not a breakpoint, it carries no direction class.
3. **Given** `variant="primary"`, **When** it renders, **Then** it carries `divider-primary`, and each of `neutral`, `secondary`, `accent`, `info`, `success`, `warning` and `error` gives its class the same way.
4. **Given** `placement="start"` or `placement="end"`, **When** it renders, **Then** it carries `divider-start` or `divider-end`, and the label sits at that end.
5. **Given** a label as `text="OR"`, in the default slot, or both, **When** it renders, **Then** the label is inside the divider, `text` before the slot.
6. **Given** `role="none"`, **When** it renders, labelled or not, **Then** the divider carries that one `role` attribute and no other.

### US-7 — A screen-reader user hears an unlabelled divider as a separator, and reads a labelled one's label — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a divider with no label, or with only whitespace in its slot, **When** a screen reader reaches it, **Then** it is announced as a separator.
2. **Given** an unlabelled divider with the bare `horizontal`, **When** it renders, **Then** the separator also has a vertical orientation; **Given** `horizontal="md"`, **Then** it has none, because ARIA cannot change at a breakpoint.
3. **Given** a divider labelled "OR", **When** a screen reader reaches it, **Then** it reads "OR", since the divider carries no role that would hide its label.

### US-8 — A developer joins buttons and inputs into one group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-join>` holding three `<c-button class="join-item">`, **When** it renders, **Then** it is a `<div>` carrying `join` with `role="group"`, and its direct children are the three buttons, each carrying `join-item` on its own element, with no wrapper between.
2. **Given** an `<input class="join-item input">` and a `<c-button class="join-item">`, **When** the join renders, **Then** both are its direct children.
3. **Given** `vertical horizontal="lg"`, **When** it renders, **Then** it carries `join-vertical` and `lg:join-horizontal`, stacking the items on small screens and lining them up from the large breakpoint; **Given** a value that is not a breakpoint, it carries no direction class.
4. **Given** `role="toolbar"`, **When** it renders, **Then** that role replaces `group`, written once.

### US-9 — A screen-reader user hears joined items as one named group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-join aria-label="Text alignment">`, **When** a screen reader reaches it, **Then** the items are announced as one group named "Text alignment".

### US-10 — A developer pins an item to a corner of their content with an indicator — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-indicator>` with a button in its default slot and a `<c-indicator.item>` in its `items` slot, **When** it renders, **Then** it is a `<div>` carrying `indicator`, and the item, a `<span>` carrying `indicator-item`, comes before the button, whichever order the slots were written in.
2. **Given** an item with `placement="bottom start"`, **When** it renders, **Then** it carries `indicator-bottom` and `indicator-start`; **Given** no placement, it carries neither and sits in daisyUI's default top-end corner; **Given** a word that is not a placement, it adds nothing and does not hide a known word beside it.
3. **Given** several items, **When** the indicator renders, **Then** each keeps its own classes and position.
4. **Given** an item with `class="badge badge-primary"`, **When** it renders, **Then** those classes are on the item beside `indicator-item`.
5. **Given** an indicator with no items, **When** it renders, **Then** its content renders unchanged inside the `indicator` root.

### US-11 — A screen-reader user hears a pinned count in words — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** the indicator's gallery example of an unread count on a button, **When** a screen reader reads it, **Then** it hears "12 unread messages", not a bare "12": the visible number is hidden from it and a visually hidden phrase sits beside it.

### US-12 — A developer builds a hero banner — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-hero class="min-h-screen">` with a heading, copy and a button in its slot, **When** it renders, **Then** it is a `<div>` carrying `hero` and the caller's classes and attributes, and the content sits inside `hero-content` and nowhere else.
2. **Given** `overlay`, **When** it renders, **Then** a `hero-overlay` element with `aria-hidden="true"` sits before `hero-content`; **Given** no `overlay` and no `overlay_class`, there is none.
3. **Given** `style="background-image: url(hero.jpg)"`, **When** it renders, **Then** the style reaches the root unchanged.
4. **Given** `overlay_class="bg-neutral/40"`, **When** it renders, **Then** the overlay is drawn, with or without `overlay`, and carries those classes; the hero does not.
5. **Given** the hero's gallery entry, **When** a developer opens it, **Then** it shows a launch banner with a heading, copy and a call to action.

### US-13 — A developer crops an image or other content to a shape with a mask — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-mask shape="squircle" src="photo.jpg" alt="Profile photo">`, **When** it renders, **Then** it is an `<img>` carrying `mask` and `mask-squircle` with that `src` and `alt`.
2. **Given** each of daisyUI's fourteen shapes, **When** it renders, **Then** it carries `mask-<shape>`; **Given** `half="1"` or `half="2"`, it also carries `mask-half-1` or `mask-half-2`.
3. **Given** a `src` and no `alt`, **When** it renders, **Then** the image carries `alt=""`, so a screen reader treats it as decorative instead of reading its file name.
4. **Given** no `src` and slotted content, **When** it renders, **Then** it is a `<div>` carrying the mask classes around that content, with no `src` or `alt`, and the caller's classes and attributes reach it.
5. **Given** no `shape`, **When** it renders, **Then** it carries only `mask` and crops nothing; **Given** a `shape` or `half` daisyUI does not define, it adds no class for it.

### US-14 — A developer piles content with a stack — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-stack>` with three cards, **When** it renders, **Then** it is a `<div>` carrying `stack` whose children are the three cards, untouched, and none of them is hidden from assistive technology.
2. **Given** `placement="top"`, **When** it renders, **Then** it carries `stack-top`, and each of `bottom`, `start` and `end` gives its class the same way; **Given** a value daisyUI does not define, it adds none.

## Behaviour

### Conventions

- All eleven follow the conventions in FS-001: the attribute vocabulary, `class` merged into the root element's own class list, other attributes passed through to the root element, colour from the semantic palette, translatable text, no script of their own, and every declared name given a default so nothing is read from the page's context, except `footer.nav`'s `class`, which has none (decisions.md, "Where the code differs").
- Particular here: `placement` takes `end` on the drawer, `center` on the footer, `start` and `end` on the divider, `top`, `bottom`, `start` and `end` on the stack, and one or two words on an indicator item. `horizontal` and `vertical` are on the divider, the footer and the join, and the drawer has `open`; each is bare for every width or takes a breakpoint name. The drawer's `drawer-side` takes `side_class` and the hero's overlay `overlay_class`. The divider and the join declare `role`, so a caller's role replaces theirs. None of them needs Alpine or any other script.

### Drawer

- `<c-drawer>` renders a `<div class="drawer">` holding the toggle checkbox, `drawer-content` around the default slot, and `drawer-side` holding the overlay label and then the `side` slot. `id` names the checkbox, never the root, so the root cannot be given an id through the tag; the annotation marks `id` required, because the opener and the overlay reach the drawer through it.
- `open` gives `drawer-open`, behind a breakpoint prefix when given one, and `placement="end"` gives `drawer-end`. `side_class` adds classes to `drawer-side`, such as `is-drawer-close:overflow-visible` for daisyUI's sidebar that collapses to icons. daisyUI's `is-drawer-open` and `is-drawer-close` variants come from its CSS, and a caller writes them in its own classes.
- daisyUI hides the checkbox without removing it, so it is the drawer's one Tab stop and Space toggles it natively. A drawer open at the current width hides the checkbox altogether, so it has no Tab stop, since there is nothing to toggle.
- The toggle is named by a translatable `aria-label`, "Toggle sidebar". The overlay holds the translatable visually hidden text "Close sidebar", since ARIA allows no `aria-label` on a `<label>`; the overlay is a pointer target, and a keyboard user closes the drawer from the toggle.
- `side` is declared with an empty default so a page variable named `side` never fills the sidebar; an attribute of that name replaces the slot.
- `<c-drawer.button>` renders `<label for="<drawer>" class="btn drawer-button">` around its slot, restyled through `class` (`btn-primary`, `btn-ghost btn-square`). It works anywhere on the page, because `for` reaches across the document, but daisyUI draws the focus ring only on an opener inside the drawer's `drawer-content`, while the toggle has focus. It has no `role` or `tabindex`, which would add a second Tab stop that Space and Enter could not operate without a script.
- Because the package names the toggle, a voice-control user who says the opener's visible text may not reach it: the toggle's `aria-label` takes precedence over the text of the label pointing at it.

### Footer

- `<c-footer>` renders a `<footer>` landmark carrying `footer`; `horizontal`, `vertical` and `placement="center"` give `footer-horizontal`, `footer-vertical` and `footer-center`.
- `<c-footer.nav>` renders a `<nav>` named by `aria-label="<title>"` that holds the title in a `<span class="footer-title">`, then its slot. The title is not a heading: daisyUI's examples use an `<h6>`, which breaks the outline of a page with no `h2` to `h5`, and the component cannot know the page's heading levels. `aria-labelledby` would need an id the template cannot make unique. With no `title` the group is unnamed and has no title.

### Divider

- `<c-divider>` renders a `<div class="divider">` holding `text` and then its slot. `horizontal` and `vertical` name the daisyUI modifier they emit, not the line's orientation: `horizontal` lays the divider out between side-by-side content, so the line is vertical.
- With no `text` and nothing but whitespace in its slot, the divider is `role="separator"`, with `aria-orientation="vertical"` when `horizontal` is given bare. The orientation follows the layout at the narrowest width, so a breakpoint `horizontal` writes none. A labelled divider has no default role, because a separator's children are presentational and the label would be hidden. A caller's `role` replaces either case.

### Join

- `<c-join>` renders a `<div class="join" role="group">` with its children directly inside, since daisyUI styles `.join > .join-item`. There is no `join.item` part: the caller gives each child `class="join-item"`, which every component accepts. `vertical` and `horizontal` give `join-vertical` and `join-horizontal`.
- The group's name is the caller's `aria-label`; the component gives none, since only the caller knows what the items do together.

### Indicator

- `<c-indicator>` renders a `<div class="indicator">` holding the `items` slot and then the default slot, whatever order the caller wrote them in: daisyUI positions each item against the wrapper, and an item that followed the content would be read after it. `items` is declared with an empty default so a page variable such as a list view's `items` never renders inside it; an attribute of that name replaces the slot.
- `<c-indicator.item>` renders a `<span class="indicator-item">` around its slot. `placement` is split on spaces and each word is checked on its own against `top`, `middle`, `bottom`, `start`, `center` and `end`; the annotation offers the nine pairs of one vertical and one horizontal word.
- A visible count means nothing on its own to a screen reader. The caller hides the number with `aria-hidden="true"` and puts a visually hidden phrase beside it, as the gallery example does.

### Hero

- `<c-hero>` renders a `<div class="hero">` with its slot inside `hero-content`. With `overlay`, or with `overlay_class`, a `<div class="hero-overlay" aria-hidden="true">` comes first, carrying `overlay_class`, which sets how strongly it dims.
- A background image goes in the caller's `style`, as in daisyUI's examples; there is no `image` attribute. The heading, copy and calls to action are the caller's markup in the slot.

### Mask

- `<c-mask>` takes one `shape` from daisyUI's fourteen (`circle`, `decagon`, `diamond`, `heart`, `hexagon`, `hexagon-2`, `pentagon`, `squircle`, `star`, `star-2`, `triangle`, `triangle-2`, `triangle-3`, `triangle-4`) and an optional `half` (`1` or `2`). With `src` it renders an `<img>` that always carries `alt`, empty unless given, because an image without the attribute is read out by its file name. Without `src` it renders a `<div>` around its slot, for a video, an SVG or a styled panel.
- The annotation marks `shape` required; without one the image or `<div>` is only marked as a mask and crops nothing.

### Stack

- `<c-stack>` renders a `<div class="stack">` around its children, untouched and all available to assistive technology; `placement` gives `stack-top`, `stack-bottom`, `stack-start` or `stack-end`.

### Documentation and gallery

- Each component is annotated for the component gallery (FS-009). The gallery cannot set one attribute to either the bare form or a breakpoint: the divider's `horizontal` and `vertical` offer the breakpoints, the footer's and the join's `horizontal` and `vertical` and the drawer's `open` offer the bare form, and each description gives the other form.
- The responsive forms are shown in the drawer's page example, the one place the gallery renders a caller's markup as written: `<c-divider horizontal="sm">` between two columns, `<c-join vertical horizontal="sm">` and `<c-footer vertical horizontal="sm">`. The drawer's description asks the viewer to set `id` to `demo-drawer`, which its opener names. The indicator's example hides its count and speaks it in words, and the mask's example crops a placeholder image.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **`placement` is the name for every placement modifier**, with daisyUI's suffixes as values; the indicator item takes one word per axis in one value.
- **Direction is two attributes, `horizontal` and `vertical`, each bare or a breakpoint**, so `vertical horizontal="lg"` is daisyUI's own responsive pattern; the drawer's `open` works the same way.
- **The divider's direction attributes name the class they emit.** `vertical` used to give `divider-horizontal` and was reversed before the first release; the undeclared `label` became the declared `text`.
- **An unlabelled divider is a separator, a labelled one has no role**, so its label stays readable.
- **The drawer's opener is a `<label class="btn drawer-button">` with no role or tabindex**: daisyUI draws its focus ring on that label, and the checkbox is the Tab stop.
- **The overlay is named by visually hidden text**, because ARIA prohibits `aria-label` on a `<label>`.
- **A footer group's title is a `<span>` that names its `<nav>` through `aria-label`**, not a heading and not `aria-labelledby`.
- **The join has no item part**: daisyUI needs `join-item` on the item itself, and a wrapper would break the styling.
- **The mask takes one `shape`**; `src` gives an `<img>` that always has `alt`, and no `src` gives a `<div>`.
- **The hero is the container only**: a background image goes in `style`, and composed hero sections stay the project's. `overlay_class` sets how strongly the overlay dims (https://github.com/django-mvp/daisy-cotton/issues/141).
- **The drawer's `side_class` reaches `drawer-side`**, which the component writes itself (https://github.com/django-mvp/daisy-cotton/issues/122).
- **Responsive examples live in the drawer's page example**, since the gallery cannot set a breakpoint on an attribute that is also bare.
- **`role` is declared on the divider and the join**, so a caller's role replaces the default and is written once.

## Out of scope

- The conventions every component follows, and the `variation` and `responsive` tags: FS-001.
- The menu that usually fills the sidebar, and the dock, whose item can toggle a drawer: FS-003. Pagination has no component, because daisyUI builds it from a join and buttons (FS-003).
- The buttons in a join: FS-002. The inputs in a join: FS-007. A badge pinned by an indicator, and the cards in a stack: FS-005.
- The mockups: FS-008.
- The gallery, its annotations and its linter: FS-009.
- Attributes on the drawer's toggle checkbox, such as binding its state to a script or rendering it checked: not offered; proposed in https://github.com/django-mvp/daisy-cotton/issues/132.
- Composed page sections built from these components, such as a hero with its heading, copy and calls to action: the host project's (README, *Scope & philosophy*, "Not page-level layout").
- Any script, such as remembering whether the sidebar was open: the host project's.

## Code

- `daisy_cotton/templates/cotton/drawer/index.html` (`<c-drawer>`), `daisy_cotton/templates/cotton/drawer/button.html` (`<c-drawer.button>`)
- `daisy_cotton/templates/cotton/footer/index.html` (`<c-footer>`), `daisy_cotton/templates/cotton/footer/nav.html` (`<c-footer.nav>`)
- `daisy_cotton/templates/cotton/divider.html` (`<c-divider>`)
- `daisy_cotton/templates/cotton/join.html` (`<c-join>`)
- `daisy_cotton/templates/cotton/indicator/index.html` (`<c-indicator>`), `daisy_cotton/templates/cotton/indicator/item.html` (`<c-indicator.item>`)
- `daisy_cotton/templates/cotton/hero.html` (`<c-hero>`)
- `daisy_cotton/templates/cotton/mask.html` (`<c-mask>`)
- `daisy_cotton/templates/cotton/stack.html` (`<c-stack>`)
- `daisy_cotton/templatetags/daisy_cotton.py` (`variation`, `responsive`; FS-001)
- Tests: `tests/test_drawer.py`, `tests/test_footer.py`, `tests/test_divider.py`, `tests/test_join.py`, `tests/test_indicator.py`, `tests/test_hero.py`, `tests/test_mask_stack.py`
- Docs: `README.md` (the component list; *Scope & philosophy*, "Not page-level layout"), `CHANGELOG.md` (v0.1.0, v0.1.2, v0.4.0), `docs/ROADMAP.md` (R3)
