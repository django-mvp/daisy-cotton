# FS-005 decisions

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/006-content-display-components/decisions.md (all of it: the opening, the sixteen unnumbered decisions, Priorities and D1 to D8)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/006-content-display-components/spec.md (its Clarifications, session 2026-09-26, every question and answer)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/007-animated-display-components/decisions.md (all of it: the opening, the twelve unnumbered decisions, Priorities and D1 to D14)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/007-animated-display-components/spec.md (its Clarifications, session 2026-09-26, every question and answer)

Each section below keeps its own numbers, and they belong to the old specification named in the "From" line above it: 006 (content display components, written for issue #15) or 007 (animated and decorative display components, written for issue #16). Both are now FS-005. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to that old specification: under "From 007.", "US3-2" is 007's user story 3, scenario 2. A T-number names a task in that specification's task list, and a code such as SPEC-001, ARCH-001, COR-001, REV-001 or SEC-001 a finding of the review the decision records. A file the text names on its own (`spec.md`, `plan.md`, `research.md`) belonged to that specification's folder, and "the plan" is its `plan.md`, with "Compositions" one of the plan's sections. Where the text names a section, a numbered item or a file of another old specification it uses the old number: 001 (the gallery demo) is now FS-009, 004 (layout components) is FS-004 for layout and FS-008 for mockups, 005 (action components) is FS-002, and 006 and 007 are this folder's. So "004's research R5" is section R5 of 004's research, carried into FS-004's research, and "006's research R3" is the section R3 below. Any other mention of an old specification gives its FS number, so 006 or 007 as a whole is FS-005. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), #12 and #14 the issues for the navigation and action components (FS-003, FS-002), #101, #102 and #103 the pull requests for the navigation, layout and action components (FS-003, FS-004, FS-002), and #96 and #107 two issues about the component gallery. "Main" means the main branch as it stood when the text was written. Roadmap items are not cited here: an "R" followed by a number is always a section of research. What the code does now, where it differs, is in "Where the code differs", below.

## How these decisions were taken

From 006.

Ambiguities in issue #15 that were resolved while writing the spec, with the reasoning behind each. The short form of every one is in `spec.md` under *Clarifications*.

From 007.

Ambiguities in issue #16 that were resolved while writing the spec, with the reasoning behind each. The short form of every one is in `spec.md` under *Clarifications*.

Clarifications, session 2026-09-26, of both specifications are each placed under their topic below, in the words the spec recorded them in.

## Which components get one

From 006.

### The accordion is included, as a thin layer over the collapse

The README's *Scope & philosophy* gives no component to anything daisyUI builds from other components, and daisyUI's accordion is the `collapse` classes used in a group. The maintainer ruled it in anyway, because adopters expect an accordion in any component library. To keep the cost of that exception low, `<c-accordion>` is drawn by `<c-collapse>` (Article XIV) and adds only the required group `name`.

From 007.

### Aura has no component

daisyUI describes aura as a light effect around the border of an important button, card or div. Its markup is a wrapper with exactly one child, the element it highlights, and it has no parts or content of its own. The README's scope gives no Cotton component to something that only modifies another component, the same reason the theme controller and pagination have none. A project writes `<div class="aura">` around the component it wants to highlight, with daisyUI's style and size classes. The README records the exclusion so an adopter looking for it learns why and how.

## The collapse and the accordion

From 006.

Clarifications, session 2026-09-26:

- Q: How do the collapse and the accordion open and close with no script, and how do they report their state? → A: Both use `<details>` and `<summary>`, which daisyUI supports for the collapse. The browser handles the keyboard and reports whether each item is expanded. An accordion is a set of collapses sharing a `name`, which the browser treats as one group where opening one item closes the others. daisyUI's radio-input method is not used: it announces each item as a radio button, and an open item cannot be closed again.
- Q: Does `<c-accordion>` wrap the whole group, or one item? → A: One item, the same as daisyUI's own accordion markup, where the group is formed by a shared name. A Cotton parent cannot hand a value down to the components in its slot, so a group wrapper would still need the name on every item and would add nothing. `name` is required on `<c-accordion>`.
- Q: Does `open` on a collapse force it open? → A: No. It renders the item already expanded, and the user can still close it. daisyUI's `collapse-open` and `collapse-close` classes, which lock the state, are not offered as attributes. They would turn the control into something that looks interactive and is not.

### Collapse and accordion use `<details>`, not radio inputs or focus

daisyUI documents three ways to build a collapse:

- **Focus (`tabindex="0"`).** The content shows while the element has focus. Nothing reports whether it is open, and it closes as soon as focus moves, so a user cannot tab into the content they just expanded.
- **Checkbox or radio input.** A checkbox is announced as a checkbox, not as a disclosure. daisyUI's accordion uses radios, which are announced as radio buttons, and an open radio item cannot be closed again.
- **`<details>` and `<summary>`.** The browser handles Enter and Space, announces the item as expanded or collapsed, and keeps it open while the user moves through its content.

Only `<details>` meets G3 without script. Browsers that support the `name` attribute on `<details>` treat items with the same name as an exclusive group, which gives the accordion its one-open-at-a-time behaviour natively. In an older browser the items still work, but more than one can be open. Nothing breaks, and the documentation says so.

### The accordion is one item, not a group wrapper

A Cotton component renders its slot content before it renders itself, in the caller's context, so a wrapper cannot pass a group name down to the items inside it. A `<c-accordion>` wrapper would therefore still need the name repeated on every item and would contribute nothing but a `<div>`. daisyUI's own accordion markup has no wrapper either: the group is the shared name. Stacking or joining the items is ordinary layout, which the caller writes (the gallery shows it).

### `open` sets the initial state, it does not lock it

`collapse-open` and `collapse-close` force a collapse's state regardless of the user. Offering them as attributes would produce something that looks like a control and does not respond. `open` maps to the native `open` attribute on `<details>`, so the item starts expanded and still closes when the user asks. A project that really wants a locked item can pass the class through `class`.

## The card

From 006.

Clarifications, session 2026-09-26:

- Q: Does the card keep its header layout with `icon`, `badges`, `footer` and `footer_end`? → A: No. It renders daisyUI's card structure: an optional figure, a body, a title, and an actions row. `title` stays as an attribute or a named slot. `actions` stays and moves into daisyUI's actions row at the foot of the body. `icon`, `badges`, `footer`, `footer_end` and `tight` go. A caller who wants an icon or badges in the title fills the `title` slot.
- Q: Does the card keep its `bg-base-100 shadow-sm` surface? → A: No. It emits `card` and the modifiers the caller asks for. Surface colour and shadow go through `class`, as in daisyUI's examples. The component cannot remove a class it always adds, so a built-in surface would stop callers from choosing their own.

### The card follows daisyUI's structure

The current card is a header row (icon, title, badges, actions) over a body and a two-part footer. None of that layout is daisyUI's. daisyUI's card is a figure, a body, a title and an actions row. Tie-break 1 (follow daisyUI) and tie-break 3 (fewer attributes) both point to the plain structure:

- `title` stays, as an attribute or a named slot, so an icon or badges can go in the heading without dedicated attributes.
- `actions` stays but moves from the header to `card-actions` at the foot of the body, where daisyUI puts it.
- `figure` is new, because daisyUI's card has a `<figure>` part and `image-full` and `card-side` only make sense with one.
- `icon`, `badges`, `footer`, `footer_end` and `tight` go. `tight` set `p-0` on the body, which `content_class` now does.

The modal still wraps its content in a card until issue #14 replaces that with daisyUI's own modal box. Whichever of the two features lands second reconciles the modal's call.

## Built-in utility classes, and classes for an inner surface

From 006.

Clarification, session 2026-09-26:

- Q: What is the extra-classes attribute for an inner element called? → A: `content_class`, the name the dropdown and modal use for their inner surface. It applies to the card's body, the avatar's image frame and the table's `<table>`. The card's `body_class` becomes `content_class`.

### The card and avatar group drop their built-in utility classes

The card always emitted `bg-base-100 shadow-sm`, and the avatar group computed a `-space-x-*` class from `size`. A component cannot take away a class it always adds, and Tailwind gives no reliable winner between two conflicting utilities on one element. Built-in utilities therefore block the caller from choosing their own. daisyUI's `card` and `avatar-group` classes stand alone, and its examples add the surface and the overlap as utilities, which is what callers now do through `class`.

The avatar group's computed class was also built by joining strings, which Tailwind cannot detect when it scans templates.

### `content_class` names every inner surface

Article XIII sends `class` to the root. The card body, the avatar frame and the table are inner elements callers regularly need to style. The dropdown and modal already call this attribute `content_class`, and Article XIII says to reuse an existing name for the same idea before coining one. The card's `body_class` is renamed to match.

From 007.

### `content_class` on the text rotate

daisyUI centres the lines with a class on the inner element, which the caller cannot reach through `class` (Article XIII sends that to the root). Every other component with one inner element a caller styles names that attribute `content_class`, so the text rotate uses the same name rather than a second one for the same idea.

## The avatar

From 006.

Clarifications, session 2026-09-26:

- Q: Which avatar attributes survive? → A: `src`, `alt`, `placeholder` and `class`. `online` and `offline` replace `status`, as daisyUI names those modifiers. `size`, `size_options`, `shape` and `variant` go: daisyUI has no avatar size or colour modifier, and Article XIII reserves `size` and `variant` for those. Width, shape and placeholder colour go through `content_class` on the image frame.
- Q: With no `size`, how big is an avatar by default? → A: The image frame gets a default of `w-12 rounded-full`, plus `bg-neutral text-neutral-content` when showing a placeholder. Giving `content_class` replaces those defaults rather than adding to them. Without a default width an avatar image renders at its natural size, which is never what a caller wants.
- Q: What does the avatar's `alt` default to? → A: Empty. An avatar almost always sits next to the person's name, where "User avatar" read aloud is noise. The documentation says to give `alt` when the avatar is the only thing identifying the person.
- Q: Which avatar group attributes survive? → A: Only `class`. `size` and `space_options` go. The group emits `avatar-group`, and the overlap (for example `-space-x-6`, as daisyUI's examples use) goes through `class`.

### The avatar keeps a default frame, replaced by `content_class`

The avatar is the one exception to the rule above. Without a width on its image frame, a photo renders at its natural size, which is never what a caller wants. So the frame defaults to `w-12 rounded-full` (plus `bg-neutral text-neutral-content` for a placeholder, daisyUI's own placeholder example colours), and `content_class` replaces the defaults rather than adding to them. That avoids the conflicting-utility problem while keeping a sensible default.

`size`, `shape` and `variant` go because daisyUI has no avatar size or colour modifier, and Article XIII reserves those names for daisyUI's modifiers. The modal lost `size` in #14 for the same reason. `status="online"` becomes the boolean `online` because daisyUI's modifiers are `avatar-online` and `avatar-offline`.

### The avatar's `alt` defaults to empty

The old default, "User avatar", is read aloud for every avatar, usually right beside the person's name. An empty `alt` marks the image as decorative, which is correct in the common case. When the avatar is the only thing identifying someone, the caller gives `alt`, and the documentation says so.

### D4 — The silhouette avatar is a placeholder too

The spec gives the frame `bg-neutral text-neutral-content` "when showing a placeholder" and puts `avatar-placeholder` on the root for placeholder text. The silhouette is shown in the same situation, when there is no photo, and needs the same centring, which `avatar-placeholder` provides (`.avatar-placeholder>div{display:flex;align-items:center;justify-content:center}`). So any avatar without `src` takes `avatar-placeholder` and the placeholder colours. The old muted `bg-base-300 text-base-content/40` silhouette goes, which also removes an opacity-modified colour class.

**ADR:** none — local to the avatar template.

## The table

From 006.

Clarifications, session 2026-09-26:

- Q: Which element of the table receives `class` and pass-through attributes? → A: The scrolling wrapper, which is the root element under Article XIII. The `<table>` takes extra classes through `content_class`. The wrapper is keyboard-focusable so a keyboard user can scroll a wide table, and it is named by the table's caption or by an `aria-label` the caller gives.
- Q: Does the table build rows and cells? → A: No. daisyUI has no row or cell classes, and components take plain values rather than data structures. The caller writes `<thead>`, `<tbody>`, rows and cells in the default slot. The gallery shows header cells with `scope`.

### The table's wrapper is the root

daisyUI wraps its table in an `overflow-x-auto` element so it scrolls on narrow screens. Under Article XIII that wrapper is the root, so `class` and pass-through attributes land there, and the `<table>` takes `content_class`. A scrollable region must be reachable by keyboard (WCAG 2.1.1), so the wrapper is focusable. A focusable region needs a name, and the natural one is the table's caption, which also names the table. A caller who does not want a visible caption gives `aria-label`, which passes through to the wrapper.

### The table takes caller-written rows

daisyUI has no row or cell classes, so row and cell components would only wrap `<tr>` and `<td>` with nothing added. Building rows from a list of values would couple the component to a data shape, which the README rules out. The caller writes the rows, and the gallery shows correct header cells.

## The stat

From 006.

Clarification, session 2026-09-26:

- Q: What are the stat's container and item called? → A: `<c-stat>` for one stat and `<c-stat.group>` for daisyUI's `stats` container, following the package's `avatar` and `avatar.group` pair. A stat is always placed in a group, even when it is alone, because daisyUI styles it inside one.

### `stat.group` names the container

daisyUI calls the container `stats` and each item `stat`. The package already has a pattern for one item plus its container: `avatar` and `avatar.group`. Following it keeps the item's name short, since the item is what callers configure, and reuses a name the package already has, as Article XIII asks.

## The status dot

From 006.

Clarification, session 2026-09-26:

- Q: How does a status dot tell a screen-reader user what it means? → A: With `label`. Given a label, the dot is exposed as an image with that name. Without one, it is hidden from assistive technology, on the assumption that text beside it says the same thing. Colour alone never carries the meaning.

### The status dot is named with `label`, or hidden

A coloured dot conveys meaning by colour alone, which fails WCAG 1.4.1 when nothing else says the same thing. With `label`, the dot becomes an image named by that text. Without it, the dot is hidden, because the usual case is a dot beside a word that already says "Online". A dot with neither label nor text is a caller error the documentation warns about.

## The timeline

From 006.

Clarification, session 2026-09-26:

- Q: Where does `timeline-box` go on a timeline item? → A: On the `end` part when `box` is given, matching daisyUI's examples where the date sits at the start and the event in a box at the end. `box="start"` puts it on the start part instead, for alternating layouts.

### Timeline box placement

daisyUI's examples put `timeline-box` on the event text, usually at the end, with the date at the start. `box` alone follows that. Alternating timelines put the box on the start for some items, so `box="start"` covers that case without a second attribute.

## Responsive modifiers

From 006.

Clarification, session 2026-09-26:

- Q: How are responsive direction changes written, such as a stat group that stacks on small screens? → A: The way the menu does it in the navigation components: `vertical` or `horizontal` as a boolean applies the class, and a breakpoint value such as `horizontal="lg"` applies it from that breakpoint. The card's `side` works the same way.

### Responsive modifiers take a breakpoint value

daisyUI shows `sm:card-side`, `lg:stats-horizontal` and `md:timeline-horizontal` as the usual responsive patterns. The navigation components already let `horizontal` take either a boolean or a breakpoint for the menu. Reusing that convention means one pattern to learn across the package.

## The carousel

From 007.

Clarifications, session 2026-09-26:

- Q: How are carousel slides written? → A: As `<c-carousel.item>` children of `<c-carousel>`, the same parent and child pattern `dock` and `breadcrumbs` use. daisyUI needs `carousel-item` on each slide, and a child component puts it there so the caller never writes the class by hand.
- Q: What are the carousel's alignment and direction attributes called? → A: Alignment is `snap`, taking `start`, `center` or `end`. daisyUI gives the class group no category name and describes it as where the items snap to. Direction follows the ruling the layout components use: two boolean attributes named as daisyUI names the modifiers, `horizontal` and `vertical`.
- Q: Does the carousel emit previous, next or indicator controls? → A: No. daisyUI builds them as ordinary links to each slide's `id`, outside the carousel's own markup. A slide accepts an `id`, and the carousel's gallery entry shows both of daisyUI's control patterns built with `<c-button href="#…">`. The component stays at daisyUI's markup, and a project that wants scripted controls is not stuck with link-based ones.
- Q: How does a keyboard user move through a carousel with no controls? → A: The carousel is a scrollable region, so it is focusable and named. Once focused, the arrow keys scroll it. It carries `role="region"`, `tabindex="0"` and a translatable `aria-roledescription` of "carousel", and takes its name from `aria-label`. Each slide is a group with the roledescription "slide".

### The carousel does not emit controls

daisyUI's carousel is one container and its items. The indicator buttons and previous/next arrows in its examples are links to each item's `id`, written beside the carousel rather than inside it. Emitting them would add attributes for button style, placement and labels (tie-break 3), and would tie every adopter to link-based controls that also scroll the page (tie-break 2). A slide accepts an `id`, and the gallery entry shows both patterns built with `<c-button href>`, which satisfies Article XIV and shows adopters the markup to copy.

### The carousel is a focusable, named region

With no controls, keyboard users need another way to move through the slides. A scrollable element that can take focus scrolls with the arrow keys in every current browser, so the carousel carries `tabindex="0"`. A focusable element needs a role and a name, so it is a `region` named by `aria-label`, with the roledescriptions "carousel" and "slide" from the WAI-ARIA carousel pattern. The roledescriptions are translatable strings because screen readers speak them.

### `snap` for the carousel's alignment

daisyUI lists `carousel-start`, `carousel-center` and `carousel-end` under the generic heading "modifier" and describes them in its examples as where the items snap to. Article XIII asks for daisyUI's own word, and "snap" is the only one it uses for the concept. `placement` would suggest the carousel's position on the page, which is not what the class does.

### Direction follows the layout components

The layout components spec rules that direction is two booleans named as daisyUI names the modifiers. The carousel uses `horizontal` and `vertical` the same way, so direction reads the same across the package.

### D5 — The carousel and the diff declare `aria-label`

Both take their name from `aria-label`, which would reach them through `{{ attrs }}` anyway. Declaring it puts a named field in the gallery's props panel, as the navbar, dock and megamenu do, so the one attribute every example needs is visible rather than left to the extra-attributes box. Neither gets a default: a component cannot invent a name.

**ADR:** none — local to two templates.

### D7 — The carousel's own gallery preview is unnamed

Gallery 1.0.0 builds a preview from declared defaults only, and the linter rejects an annotation default that differs from `<c-vars>`. `aria-label` has no default, because the component cannot invent a name. So the carousel entry's own preview is an unnamed region. SC-004's named carousel is the `mockup.browser` composition, which the carousel's description names. The pull request lists this as a known gap against SC-004.

**ADR:** none — a limit of the gallery version in use.

### D8 — How the carousel's translation test works

`{% trans "carousel" %}` does not call `django.utils.translation.gettext` directly: `TranslateNode.render` marks the filter expression for translation and resolves it, and `FilterExpression.resolve` (`django/template/base.py`) calls `gettext_lazy`, imported by name into that module at import time. Patching `django.utils.translation.gettext` therefore does nothing — the lazy wrapper already closed over the real function. `tests/test_carousel.py::TestCarouselTranslation` patches `django.template.base.gettext_lazy` itself, which is the name `FilterExpression.resolve` actually looks up at call time, with a function returning a marked string (`"[t]carousel[/t]"`), no `.po`/`.mo` catalog involved. Verified by mutation: hard-coding `aria-roledescription="carousel"` in the template makes the test fail on the unmarked string, then the template was reverted.

**ADR:** none — a testing technique, not a design choice; recorded so later stories' no-script/translation tests don't rediscover it.

## The chat bubble

From 007.

Clarification, session 2026-09-26:

- Q: What does the chat bubble take as attributes and what as slots? → A: `placement` (`start` or `end`, daisyUI's own name for the class group, defaulting to `start` because daisyUI requires one) and `variant` for the bubble colour. The message is the default slot. `image`, `header` and `footer` are named slots rendered in `chat-image`, `chat-header` and `chat-footer`. An avatar goes in the `image` slot as `<c-avatar>`, so the chat bubble does not copy the avatar's attributes.

### The chat bubble's avatar is a slot

daisyUI puts avatar content inside `chat-image`. Accepting `src`, `alt` and `size` on the chat bubble would copy `<c-avatar>`'s attributes, which then drift when the avatar changes. An `image` slot holding `<c-avatar>` keeps one definition of an avatar (Article XIV) and lets a project put an icon or initials there instead.

### The chat bubble defaults to `start`

daisyUI requires a placement class. Defaulting to `start` means `<c-chat>` with no attributes renders valid markup, and `start` is the side daisyUI's examples show first.

### D9 — The two-sided conversation's avatars carry no alt text of their own

`mockup.window`'s composition names each speaker in the chat's `header` slot (FR-015), so the `<c-avatar>` in each bubble's `image` slot sits beside that name. `avatar`'s own `alt` prop documents "leave empty unless the avatar is the only thing identifying the person — beside a name it is usually noise", so the composition's four avatars carry `alt=""`. `chat.html`'s own isolated `@slot:image` example has no header alongside it, so it keeps a descriptive `alt` there.

**ADR:** none — applies `avatar`'s own documented rule; local to one gallery example.

## The countdown

From 007.

Clarifications, session 2026-09-26:

- Q: How does a screen reader read the countdown? → A: As the number it renders, never as an animated count. daisyUI's CSS hides the element that holds the number and draws the digits as generated text listing every number from 00 to 99, so the animated number is hidden from assistive technology and a visually hidden copy of the value follows it. The component carries no `aria-live`: it ships no script, and announcing each change is a project's to add if it animates the number.
- Q: What does the countdown do with a value outside 0–999 or a value that is not a number? → A: It renders the value as given and raises no error. daisyUI animates only 0 through 999, and the documentation says so. Autoescaping keeps any value from breaking out of the `style` attribute.

### The countdown does not validate its value

A countdown's value almost always comes from the server's clock or a script. Refusing a value outside 0–999 would turn a presentation limit into a page error. The component renders what it is given, Django's autoescaping keeps the value inside the `style` attribute, and the documentation states daisyUI's range.

### D2 — The countdown's value defaults to 0

The spec gives `value` no default. With an empty one, `<c-countdown />` and the gallery preview would render `--value:;` and draw nothing. A counter's natural starting point is 0, a non-empty default still keeps a page variable named `value` from leaking in, and FR-017 is unaffected: whatever the caller gives is rendered as given.

**ADR:** none — local to the countdown template.

### D12 — The countdown gives screen readers the rendered number

The maintainer's ruling on D6's SPEC-001: no script of any kind, and a screen reader gets the number as rendered rather than an animated count. The spec's FR-016, FR-018, User Story 3 and its countdown clarification and edge case now say so. The animated span carries `aria-hidden="true"` and a visually hidden copy of the value follows the countdown span. The copy cannot sit inside it, because daisyUI hides every direct child of `.countdown` and `visibility` is inherited. `aria-live` and `aria-label` go: nothing in the package changes the number, and a project that animates it and wants changes announced overrides the component.

**ADR:** none — local to the countdown template, and recorded in the spec itself.

## The diff

From 007.

Clarification, session 2026-09-26:

- Q: What are the diff's slots called? → A: `item_1` and `item_2`, daisyUI's part names with the underscore the other components use where daisyUI has a hyphen (`main_action` for `fab-main-action`). The component emits the resizer handle itself.

### `item_1` and `item_2` for the diff

These are daisyUI's part names. `before` and `after` would read better in the common case but invent a parallel vocabulary (tie-break 1), and a diff does not always compare a before with an after. The underscore follows the FAB's `main_action` for `fab-main-action`.

### D1 — The diff leaves out daisyUI's `role="img"`

daisyUI's diff example puts `role="img"` on both items. An element with that role exposes none of its children, and these carry no name of their own, so a screen reader would get neither item's image alt nor its text. FR-005 and FR-020 require both items' content to stay available. FR-019's "any further attributes daisyUI's documented diff markup carries" is read as the two `tabindex="0"`s, which give keyboard users a way to see each item, and not the role (research R3, R4).

**ADR:** none — local to the diff template.

## The hover gallery, the hover 3D card and the text rotate

From 007.

Clarifications, session 2026-09-26:

- Q: How are the hover gallery's images and the text rotate's lines passed in? → A: As the default slot. The caller writes the `<img>` elements, each with its own `alt`, or the line elements, each with its own classes. A list attribute would have to reinvent `alt`, sizes and per-line styling as attributes.
- Q: What does the hover 3D card emit around its content? → A: The default slot as its first child, followed by the eight empty hover zones daisyUI requires. The zones are hidden from assistive technology. `href` makes the root an `<a>`, which is daisyUI's way to make the whole card a link.
- Q: The hover effects, the text rotation and the diff resizer are pointer-driven. How do they meet the accessibility bar? → A: No content is hidden from assistive technology. Every hover gallery image, every text rotate line and both diff items stay in the accessibility tree, and only the visual effect needs a pointer. Reduced-motion handling and pausing belong to daisyUI's CSS, which this package does not ship. Each component's documentation states what a keyboard or screen-reader user gets, and what daisyUI's CSS does not provide.

### Slots, not list attributes, for images and lines

A hover gallery's images need `alt`, and sometimes `width`, `height` and `loading`. A text rotate's lines often carry their own colours. A list attribute would have to reinvent each of those, and slots already carry them.

### Pointer-only effects

The hover gallery, the hover 3D card, the diff resizer and the text rotate's pause all respond to a pointer only, and daisyUI's CSS drives each one. The package ships no CSS or script, so it cannot add keyboard equivalents without breaking README scope. What it controls is the markup: every piece of slot content stays in the accessibility tree, the effect-only elements are hidden from it, and each component's documentation says what non-pointer users get.

### D10 — The hover gallery's template file is `hover_gallery.html`, not `hover-gallery.html`

`COTTON_SNAKE_CASED_NAMES` is unset (default `True`), so django-cotton resolves `<c-hover-gallery>` by
replacing `-` with `_` in the tag name before looking up the template: `cotton/hover_gallery.html`, falling
back to `cotton/hover_gallery/index.html`. A file named `hover-gallery.html` never resolves. Verified: the
new tests failed with `TemplateDoesNotExist: cotton/hover_gallery/index.html` against the hyphenated
filename, and passed once renamed to the underscore form.

**ADR:** none — a fixed behaviour of the templating library already in use, not a design choice.

### D11 — The card's `@slot:figure` example calls `<c-hover_gallery>`, not `<c-hover-gallery>`

The gallery's own unknown-component lint (`django_cotton_gallery.core.linter._scanners.scan_unknown_components`)
compares a template's `<c-X>` references against `known_tags` built verbatim from each catalog component's
file name (`Component.path`, from `scanner.py`'s `file.stem`) — it does not apply django-cotton's own
hyphen-to-underscore normalization. D10 already named the component's file `hover_gallery.html`, so the
catalog's only known tag for it is `hover_gallery`; a `<c-hover-gallery>` reference anywhere the lint scans
(a `.html` file under `cotton/`) is flagged `unknown-component`, even though it renders correctly. `card`'s
`@slot:figure` annotation is one such scanned file, so its example calls `<c-hover_gallery>`. Both forms
render identically — Cotton's own resolver folds `-` to `_` before ever comparing to the gallery's
underscore-only view — so this changes nothing about what the gallery entry shows. Verified by rendering the
annotation's parsed `content` by hand through `AnnotationParser` + the Cotton compiler: the card's figure
holds a `hover-gallery` figure with the four hat images and their alt text, in order.

**ADR:** none — a workaround for the same underlying gallery-linter limitation D10 names, not a design
choice. Flagged at the time: US6 (`hover-3d`) and US7 (`text-rotate`) will hit the identical mismatch the
first time either tag is written into a scanned `.html` file (a gallery composition), not just their own
component's tests.

## Gallery examples

From 007.

### D3 — Multi-instance gallery scenarios are shown in host entries

The gallery renders one preview per component (research R6), and FS-009 rules out a demo page of the project's own. Scenarios that need several instances or markup beside the component (the carousel's indicator row, a conversation, a countdown clock, a gallery inside a card, a linked 3D card, a text comparison, an inline and a centred text rotate) are written into the slot examples of `mockup.browser`, `mockup.window`, `hero` and `card`, and each component's description names where. This is how FS-005 showed its accordion groups.

**ADR:** none — follows the approach FS-005 already set for the gallery.

### D4 — Gallery examples use daisyUI's stock images

The components in this group exist to show images, and the hover gallery only works with images of one size. The existing `src="..."` placeholders draw broken images. Examples use the stock images daisyUI's own documentation uses for these components (research R8). They appear only in annotations, which the gallery reads, so the package ships no reference to them in rendered output.

**ADR:** none — a choice of example content.

## How the stories were prioritised

From 006.

### Priorities

Priorities reflect how many adopters need each component: cards, tables and badges on nearly every page (P1); collapse and accordion, avatar, stat and list in most applications (P2); timeline, kbd and status in some (P3).

From 007.

### Priorities

Priorities reflect how many adopters need each component: the carousel in most kinds of project (P1), the chat bubble and countdown in many (P2), and the diff, hover gallery, hover 3D card and text rotate in some (P3).

## Building and review

From 006.

### D1 — Built on main while three other component pull requests are open

Pull requests #101 (navigation components), #102 (layout components) and #103 (action components) are open and unmerged. This feature depends only on #11, which is delivered, so it is built alongside them rather than after them. This feature branches from main and builds on none of them. All four change the README's component count and list and append to the CHANGELOG, so whichever merges later resolves those lines by hand. #103 rewrites the modal this feature adjusts (research R7). The `responsive` breakpoint check is copied from #102 and `unique_id` from #103 byte for byte, so those two reconcile as identical code.

**ADR:** none — a sequencing note for concurrent branches, nothing later inherits it.

### D2 — The pre-existing card test is rewritten

`tests/test_card.py` asserts the `bg-base-100 shadow-sm` surface, which FR-012 removes. It is rewritten to the new contract in T002. The behaviours it guarded that survive (the root is the card, `class` merges into its one class list, extra attributes reach it, the body sits directly inside) are asserted again. `tests/test_modal.py` is not changed: the modal keeps its output on this branch (T004), and its new tests are additions.

**Why:** Article I forbids changing a pre-existing test without a recorded decision. This is it.

**ADR:** none — local to this feature's approved breaking changes, recorded in the CHANGELOG.

### D3 — The modal keeps its contract until the action components land

The spec's edge case says the modal keeps rendering its title, body and actions if this feature lands first. The modal on main also forwards `icon`, `footer` and `footer_end` to the card, all of which the card loses. Rather than drop three documented modal attributes in a feature about content display, the modal declares `title` and `icon` and renders them into the card's `title` slot, and renders `footer` and `footer_end` itself. Its actions now sit at the foot of the card body, where daisyUI puts them. It also adds the `bg-base-100 shadow-sm` surface the card no longer draws, or the dialog would be transparent. #103 replaces all of this with daisyUI's own modal box.

**ADR:** none — a stopgap that the next feature to touch the modal removes.

### D5 — Design review applied

One design review, from three angles. Findings and what was done:

- **SPEC-001, high.** Gallery 1.0.0 renders an entry as one component tag, so an accordion group, a second group, a key combination, a status dot beside text, a badge inside a button and several avatar widths cannot be shown in those components' own entries. Each is shown inside the slot example of a component that holds free markup, where an application would write it: two accordion groups and a badge in a button in the card's entry, a key combination and a status beside text in the table's entry, three avatar widths and shapes in the avatar group's entry (plan "Compositions"). Each item's description names the entry that shows it. The markup-level tests for these scenarios are unchanged.
- **SPEC-002, medium.** The modal's title slot drew an empty icon for a title-only modal. Each piece is now guarded on its own, with a test.
- **ARCH-001, medium.** An unnamed Tailwind `group` on the timeline item would let any enclosing `.group` hide its connectors. The group is named `group/item`.
- **SPEC-003, low.** The stat's `0` guard only matters for a dynamic `:value`, so its test uses `:value="0"`.
- **SPEC-004, low.** The accessibility run checks the table wrapper's focus indicator.

Editorial notes applied in the same pass: the component count, the accordion's deliberate lack of a `class` declaration, the modal's footer row now sitting above its actions, and the gallery select not offering the bare breakpoint form.

**ADR:** none — plan corrections local to this feature.

### D6 — Changes made directly while finishing the build

Four changes, each small enough to make directly rather than send back for another implementation pass.

- One test module, `tests/test_content_display_no_script.py`, renders every component in this group from a caller's string with its slots and modifiers filled and asserts there is no `<script>` and no `on*=` attribute (SC-003). The stories had each left this check out. It fails when an `onclick` is added to one template.
- `collapse.html`, `accordion.html` and `timeline/item.html` no longer load the `daisy_cotton` tag library, which none of them uses.
- The README's component count is 32 (21 before this feature, 11 added). It had read 29.
- The roadmap's data display item names the components that now exist.

Every acceptance scenario that rendered markup can show has a test. The scenarios that need a browser (keyboard operation, the accordion's one-open-at-a-time behaviour, the table's scrolling, the timeline's connector, the gallery entries) are checked in the accessibility run.

**ADR:** none — local edits inside this feature.

### D7 — Code review and accessibility run applied

The code review approved with two medium and four low findings, all verified but one. The accessibility run found one defect: daisyUI draws no focus ring on a collapse's summary, so a keyboard user could not see where focus was. Everything was fixed in one pass (T025–T029):

- **Focus ring.** The summary carries a `focus-visible` outline, probed in Chromium as a solid 2px ring in the theme's content colour.
- **COR-001, COR-002, medium.** Two tests could not fail: the card's actions-at-the-foot test used a bare-text body, and nothing asserted the modal's surface colour. Both now fail when the behaviour is removed.
- **COR-003 to COR-006, low.** The modal declares `class`, `actions`, `footer` and `footer_end` with empty defaults, and its annotations and the CHANGELOG describe it as it now renders. The timeline item's `box` is annotated with its two values.

The review's notes on the card's gallery examples (the figure's `alt`, the spacing in "Cart 3") and on an untitled collapse were applied in the same pass.

**ADR:** none — local fixes inside this feature.

### D8 — Merged with the navigation, layout and action components

#101, #102 and #103 merged to main while this pull request was open, and main was merged into this branch:

- **The modal is main's.** #103 replaced the card inside the modal with daisyUI's own modal box, so the stopgap in D3 and its tests go. The modal no longer depends on the card.
- **The template tags are main's.** The `responsive` breakpoint check and `unique_id` were copied unchanged from #102 and #103, so they merged to identical code.
- **The README's count is 55.** Main read 32, the count after #101, and #102 and #103 had added twelve components without updating it. The figure is now counted from the templates: 44 on main plus 11 here. The list names every component.
- **CHANGELOG.** Both sides were kept. The duplicate `unique_id` entry is merged into main's, and the line about the modal's actions moving is dropped because it describes the stopgap.

**ADR:** none — a merge of concurrent branches.

From 007.

### D6 — Design review applied

One design review, from three angles. Verified findings and what was done:

- **SPEC-001 (high), the countdown is not readable by screen readers.** With daisyUI 5.7.46's CSS, the element FR-016 puts `aria-live` and `aria-label` on is `visibility:hidden`, so it leaves the accessibility tree, and the digits are drawn by generated content that lists every number from 00 to 99. Chromium's accessibility tree for `<c-countdown value="42">` holds the two lists and no 42. US3-2 and FR-005 cannot be met with FR-016's markup. This is a spec fault, not a plan fault, so it goes to the maintainer and US3 is built last, after his ruling.
- **SPEC-002 (medium).** The gallery's inline preview is a `srcdoc` frame where a link to `#slide2` navigates the frame to the parent page. The carousel's description says to try the controls in the entry's raw view, and the browser check does so.
- **SPEC-003 (medium).** Recorded as D7.
- **SPEC-004 (medium).** FR-007 for the carousel added to T002 and the plan.
- **SEC-001 (low).** A countdown `value` holding `;` adds CSS declarations inside the `style` attribute. No validation (FR-017). The plan's security row is corrected and the description says the value must be a number.
- **SPEC-005 (low).** D1 confirmed in the browser: without `role="img"` both items' content is exposed, and the two `tabindex="0"`s move the resizer as research R3 says. The pull request names the reading.
- **ARCH-001 (low).** T001 names how the translation test works.
- Review notes carried into tasks: the diff's text example wraps each item's text in one element, the linked 3D card example has no actions, and the text rotate's reduced-motion wording defers to daisyUI's CSS.

**ADR:** none — plan corrections local to this feature.

### D13 — Finishing the build

Every FR and SC has a task with a test or a browser check behind it. The browser check ran on the six components before the countdown, then on the countdown and the hero clock after it. No migrations. The cleanup pass found nothing to simplify: every template is the markup the plan names. One template comment that cited a planning document was reworded. The gallery linter's handling of hyphenated tags (D11) is filed as #107, alongside #96.

**ADR:** none — local to this feature.

### D14 — Code review applied

One code review, for correctness and against the spec. Verdict: approve.

- **REV-001 (medium), declined.** It asked for tests asserting the wording of each component's description and the README's aura sentence. The maintainer's standing rule is that copy is never pinned by a test (it is his to change when he reviews the pull request). The countdown story's tests that asserted description wording and the example clock's numbers and labels are removed or reduced to behaviour: four countdowns, each with a visible label and a hidden copy equal to its number.
- **REV-002 (low), fixed.** The browser check now covers the countdown and the hero clock, and waits out daisyUI's transition before reading the diff's resizer. D13 says what ran.
- Notes applied: research R3 points at D12, the plan's hero composition uses the underscored spelling the annotation needs, and the task boxes are ticked. The doubled `djlint:off` in `hover_3d.html` matches `button.html`, which it copies, and stays.

**ADR:** none — local to this feature.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where history shows it.

### The card

- **`title`, `figure` and `actions` are each an attribute as well as a named slot** (006's FR-009 and FR-010, US1 scenarios 3 and 4, name `figure` and `actions` as slots only). `daisy_cotton/templates/cotton/card/index.html` declares all three in `<c-vars>` and annotates each as a text prop; a named slot of the same name sets the same variable.
- **The modal no longer draws a card** (research R7, the closing paragraph of "The card follows daisyUI's structure", D3, and 006's edge case on the modal). D8 records that the action components replaced the card inside the modal with daisyUI's own modal box before this work merged, so the stopgap went. `daisy_cotton/templates/cotton/modal/index.html` holds no `<c-card>`; the modal is FS-002's.

### The collapse and the accordion

- **The summary draws its own focus ring** (research R5 expected the browser's own ring to show). The accessibility run found daisyUI draws none on a collapse's summary (D7), so `<summary>` carries `focus-visible:outline-2 focus-visible:-outline-offset-2` (`daisy_cotton/templates/cotton/collapse.html`; `tests/test_collapse.py::TestCollapseFocusRing`).
- **`name` is not declared on the collapse, and `class` is not declared on the accordion.** `collapse.html` leaves `name` to pass through to `<details>`; `accordion.html` declares only `name` and `title` and hands everything else to `<c-collapse>` through `:attrs` (CHANGELOG v0.1.0; D5's editorial notes).

### The avatar

- **Every avatar without `src` carries `avatar-placeholder` and the neutral placeholder colours, the silhouette included** (006's FR-021, US5 scenario 3 and the clarification on the default size name them for placeholder text only). D4 records why; `daisy_cotton/templates/cotton/avatar/index.html` tests `not src` for both, and CHANGELOG v0.1.0 says so (`tests/test_avatar.py::TestAvatarPlaceholder`, `::TestAvatarFrameContentClass::test_content_class_replaces_the_placeholder_defaults_too`).
- **The avatar group's gallery example shows no overlap and a broken photo** (006's US5 scenario 8 asks for an overlapping group and a photo avatar). The example in `avatar/group.html` writes `src="..."` for its photo, the placeholder 007's research R8 says draws a broken image, and gives the group no `-space-x-*` class.

### The stat

- **The figure comes first** (006's FR-025 lists `title`, `value` and `desc`, then the figure and the actions). `daisy_cotton/templates/cotton/stat/index.html` writes `stat-figure` before `stat-title`, as daisyUI's own markup does; title, value and description still read in that order after it (`tests/test_stat.py::TestStatFigure::test_figure_slot_renders_in_stat_figure_before_the_title`).

### The timeline

- **`middle` is an attribute as well as a slot, and the item's `<li>` carries `group/item`** (006's FR-030 names `middle` a slot only and gives the item no class). `daisy_cotton/templates/cotton/timeline/item.html` declares `middle` in `<c-vars>` and starts the item's class list with `group/item`, the named group research R4 and D5 (ARCH-001) describe. `box` also accepts `"end"`, which does what the bare attribute does.

### The README's count

- **The README counts eighty-three components** (D6 records 32 and D8 55). The count has grown with every later feature; README *Status*.

### The carousel

- **`horizontal` and `vertical` take a breakpoint as well as the bare attribute** (the clarification on alignment and direction, "Direction follows the layout components" and 007's FR-009 call them booleans). `daisy_cotton/templates/cotton/carousel/index.html` writes both with the `responsive` tag, the CHANGELOG entry for v0.1.0 lists them as "each a boolean or a breakpoint", and research R1 notes daisyUI ships the prefixed classes (`tests/test_carousel.py::TestCarouselDirection::test_horizontal_breakpoint_gives_the_responsive_class`).
- **The note that a link to a slide also scrolls the page, and that the inline preview cannot follow it, is a template comment, not part of the gallery entry** (007's edge case on links to a slide, D6 SPEC-002: "The carousel's description says to try the controls in the entry's raw view"). `carousel/index.html` holds both sentences in a `{% comment %}` block, which the gallery does not show; its `@description` and `carousel/item.html`'s say neither.
- **The carousel's own gallery preview is still unnamed**, as D7 records: `aria-label` has no default (`carousel/index.html`).

### The countdown

- **No element carries `aria-live` or `aria-label`, and the number a screen reader reads is a visually hidden copy after the countdown** (research R2's markup, R3's countdown row, R7's countdown check, which describe daisyUI's documented markup and the first plan). D12 settles it: the animated span carries `aria-hidden="true"`, and `<span class="sr-only">` holding the value follows the root span (`daisy_cotton/templates/cotton/countdown.html`; `tests/test_countdown.py::TestCountdownMarkup::test_nothing_carries_aria_live_or_aria_label`, `::test_hidden_copy_follows_the_countdown_span_outside_it`).
- **daisyUI's `--digits` variable is not offered** (research R2 notes it). The countdown's description says zero-padding with `--digits` needs an override of the component.

### The chat bubble and the diff

- **`image`, `header` and `footer` on the chat, and `item_1` and `item_2` on the diff, are attributes as well as named slots** (the clarifications on the chat's attributes and the diff's slots call them slots). `daisy_cotton/templates/cotton/chat.html` and `diff.html` declare each in `<c-vars>` and annotate each as a text prop.

### Hyphenated tags in gallery examples

- **D11's prediction came true.** The hero's example writes `<c-text_rotate>` and `mockup.browser`'s writes `<c-hover_3d>`, as the card's writes `<c-hover_gallery>` (`daisy_cotton/templates/cotton/hero.html`, `mockup/browser.html`, `card/index.html`), because the gallery's linter knows only the underscored tag. A developer writes the hyphenated tag. The linter's limit is open as https://github.com/django-mvp/daisy-cotton/issues/107.

### Gallery examples

- **Some examples 006 asked for are not in the entries** (US3 scenario 6, an empty badge; US5 scenario 8, an overlapping avatar group and a photo avatar that loads; US7 scenario 4, a list whose images load). The badge's slot example is the text "New" (`badge.html`), the avatar group's is described above, and the list's three row images write `src="..."` (`list/index.html`).

### Browser checks

- **No test in the suite runs a browser** (006's research R8, D6 and D7; 007's research R7, D13 and D14). While each feature was built, a script drove the running gallery in Chromium with Playwright. For 006 it ran axe-core on each touched entry and a scripted keyboard walk of the collapse, the accordion's one-open behaviour on the card entry's two groups, and the table's scrolling (research R8), and found the collapse's missing focus ring (D7). For 007 it ran axe-core with scripted checks of the carousel's keyboard scrolling, the diff's two Tab stops and the accessibility snapshots of the diff, the hover gallery, the hover 3D card and the text rotate (research R7), first on the six components other than the countdown, then on the countdown and the hero clock (D13, D14). Neither script moved a pointer, so the hover, tilt and rotation effects themselves were never checked, and research R8 lists no step for the timeline's connector, although D6 says the accessibility run covers it. The suite asserts only what rendered markup shows. `.github/workflows/tests.yml` has no browser step.
