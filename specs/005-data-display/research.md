# FS-005 research

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/006-content-display-components/research.md (all of it: the opening and R1 to R8)
- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/007-animated-display-components/research.md (all of it: the opening and R1 to R8; its opening is word for word 006's and appears once)

Each section below keeps its own numbers, and they belong to the old specification named in the "From" line above it: 006 (content display components, written for issue #15) or 007 (animated and decorative display components, written for issue #16). Both are now FS-005. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to that old specification: under "From 007.", "US3-2" is 007's user story 3, scenario 2. A T-number names a task in that specification's task list, and a code such as SPEC-001, ARCH-001, COR-001, REV-001 or SEC-001 a finding of the review the decision records. A file the text names on its own (`spec.md`, `plan.md`, `research.md`) belonged to that specification's folder, and "the plan" is its `plan.md`, with "Compositions" one of the plan's sections. Where the text names a section, a numbered item or a file of another old specification it uses the old number: 001 (the gallery demo) is now FS-009, 004 (layout components) is FS-004 for layout and FS-008 for mockups, 005 (action components) is FS-002, and 006 and 007 are this folder's. So "004's research R5" is section R5 of 004's research, carried into FS-004's research, and "006's research R3" is the section R3 below. Any other mention of an old specification gives its FS number, so 006 or 007 as a whole is FS-005. An "Article" is an article of `CONSTITUTION.md`, and a "tie-break" one of the tie-breaks in the README's *Scope & philosophy*. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), #12 and #14 the issues for the navigation and action components (FS-003, FS-002), #101, #102 and #103 the pull requests for the navigation, layout and action components (FS-003, FS-004, FS-002), and #96 and #107 two issues about the component gallery. "Main" means the main branch as it stood when the text was written. Roadmap items are not cited here: an "R" followed by a number is always a section of research. What the code does now, where it differs, is in [decisions.md](decisions.md), "Where the code differs".

## Where the evidence comes from

From 006 and 007 (the same paragraph in both).

Evidence behind the plan. Third-party behaviour is cited from what this repository resolves: django-cotton 2.6.1 and django-cotton-gallery 1.0.0 in `.venv/lib/python3.13/site-packages/`, and daisyUI 5.7.46, the build `https://cdn.jsdelivr.net/npm/daisyui@5` serves to the demo (`demo/templates/django_cotton_gallery/_extra_head.html`).

## daisyUI's class names

From 006.

### R1. daisyUI 5 class names for this feature

Read from the served `daisyui.css` (5.7.46):

| Component | Classes |
|---|---|
| card | `card`, `card-body`, `card-title`, `card-actions`, `card-border`, `card-dash`, `card-side`, `card-xs`, `card-sm`, `card-md`, `card-lg`, `card-xl`, `image-full` |
| table | `table`, `table-zebra`, `table-pin-rows`, `table-pin-cols`, `table-xs`, `table-sm`, `table-md`, `table-lg`, `table-xl` |
| badge | `badge`, `badge-neutral`, `badge-primary`, `badge-secondary`, `badge-accent`, `badge-info`, `badge-success`, `badge-warning`, `badge-error`, `badge-outline`, `badge-dash`, `badge-soft`, `badge-ghost`, `badge-xs`, `badge-sm`, `badge-md`, `badge-lg`, `badge-xl` |
| collapse | `collapse`, `collapse-title`, `collapse-content`, `collapse-arrow`, `collapse-plus`, `collapse-open`, `collapse-close` |
| avatar | `avatar`, `avatar-group`, `avatar-online`, `avatar-offline`, `avatar-placeholder` |
| stat | `stats`, `stats-horizontal`, `stats-vertical`, `stat`, `stat-title`, `stat-value`, `stat-desc`, `stat-figure`, `stat-actions` |
| list | `list`, `list-row`, `list-col-grow`, `list-col-wrap` |
| timeline | `timeline`, `timeline-start`, `timeline-middle`, `timeline-end`, `timeline-box`, `timeline-vertical`, `timeline-horizontal`, `timeline-compact`, `timeline-snap-icon` |
| kbd | `kbd`, `kbd-xs`, `kbd-sm`, `kbd-md`, `kbd-lg`, `kbd-xl` |
| status | `status`, `status-neutral`, `status-primary`, `status-secondary`, `status-accent`, `status-info`, `status-success`, `status-warning`, `status-error`, `status-xs`, `status-sm`, `status-md`, `status-lg`, `status-xl` |

`collapse-open` and `collapse-close` are the two classes SC-001 excludes. `list-col-grow` and `list-col-wrap` go on a row's children, so they are reached through the documented example, not an attribute (FR-028).

From 007.

### R1. daisyUI 5 class names for this feature

Read from the served `daisyui.css` (5.7.46):

| Component | Classes |
|---|---|
| carousel | `carousel`, `carousel-item`, `carousel-start`, `carousel-center`, `carousel-end`, `carousel-horizontal`, `carousel-vertical` |
| chat | `chat`, `chat-start`, `chat-end`, `chat-image`, `chat-header`, `chat-footer`, `chat-bubble`, `chat-bubble-neutral`, `chat-bubble-primary`, `chat-bubble-secondary`, `chat-bubble-accent`, `chat-bubble-info`, `chat-bubble-success`, `chat-bubble-warning`, `chat-bubble-error` |
| countdown | `countdown` |
| diff | `diff`, `diff-item-1`, `diff-item-2`, `diff-resizer` |
| hover 3D | `hover-3d` |
| hover gallery | `hover-gallery` |
| text rotate | `text-rotate` |
| aura (no component) | `aura`, `aura-dual`, `aura-glow`, `aura-gold`, `aura-holo`, `aura-rainbow`, `aura-silver`, `aura-xs`–`aura-xl` |

daisyUI's class reference files `carousel-start`, `carousel-center` and `carousel-end` under "modifier" and `carousel-horizontal`/`carousel-vertical` under "direction", while `chat-start`/`chat-end` are filed under "placement". The build ships every one of these behind the `sm:`–`2xl:` prefixes too (`\:carousel-vertical` and the rest are in the CSS), so a breakpoint value on the carousel's direction emits a class that exists.

## daisyUI's markup for the animated and decorative components

From 007.

### R2. daisyUI's markup for each component

From daisyUI's class reference (the `llms.txt` file daisyUI publishes) and its component pages:

- **Carousel**: `<div class="carousel {MODIFIER}">` holding `carousel-item` divs. `w-full` on each item makes a full-width carousel. The previous/next and indicator examples are links (`<a href="#slide2" class="btn …">`) to each item's `id`. Previous/next links sit inside each item, positioned over it (`carousel-item relative` holding an `absolute` row); indicator links sit in a row after the carousel.
- **Chat**: `<div class="chat chat-start">` with optional `chat-image`, `chat-header`, then `chat-bubble`, then optional `chat-footer`. A placement class is required.
- **Countdown**: `<span class="countdown"><span style="--value:{n};" aria-live="polite" aria-label="{n}">{n}</span></span>`. daisyUI also documents a `--digits` variable (2 or 3) for zero-padding, set in the same `style`.
- **Diff**: `<figure class="diff aspect-16/9" tabindex="0">` holding `<div class="diff-item-1" role="img" tabindex="0">`, `<div class="diff-item-2" role="img">` and an empty `<div class="diff-resizer">`.
- **Hover 3D**: a `<div>` or `<a>` with `hover-3d` and exactly nine children: the content, then eight empty `<div>`s.
- **Hover gallery**: `<figure class="hover-gallery max-w-60">` holding up to ten same-size `<img>`s.
- **Text rotate**: `<span class="text-rotate">` wrapping one `<span>` that holds up to six line elements. Centring is `justify-items-center` on the inner span.

## Declaring a name, and the page's context

From 006.

### R2. A hyphenated attribute must be declared hyphenated

Probed with a throwaway component under Cotton 2.6.1:

| Declared in `<c-vars>` | Caller writes | Variable | Left in `{{ attrs }}` |
|---|---|---|---|
| `pin_rows=""` | `pin-rows` | `pin_rows` = True | `pin-rows` (leaks onto the element) |
| `pin-rows=""` | `pin-rows` | `pin_rows` = True | nothing |
| `pin-rows=""` | `pin-rows="lg"` | `pin_rows` = "lg" | nothing |

Cotton exposes a hyphenated attribute under its underscored name either way, but strips it from the pass-through only when the declaration is spelled the way the caller writes it. `image-full`, `pin-rows`, `pin-cols` and `snap-icon` are therefore declared hyphenated and read underscored. `tests/test_declared_attributes.py` already accepts both spellings (`spellings = {name, name.replace("-", "_")}`).

### R3. A declared name falls through to the page's context

As 004's research R5 and 005's research R5: a name declared in `<c-vars>` with no default resolves from the caller's template context when the caller leaves it out. `title`, `caption`, `value`, `src` and `start` are all names a page is likely to have in its context. Every name this feature declares, `class` included, gets `=""`, and each component has one test rendering it inside a context that carries its declared names.

From 007.

### R5. A declared name falls through to the page's context

As 006's research R3: a name declared in `<c-vars>` with no default resolves from the caller's template context when the caller leaves it out. `value`, `image`, `header`, `footer` and `href` are all names a page is likely to have in its context. Every name this feature declares gets a default (`=""`, or `placement="start"` and `value="0"`), and each component has one test rendering it inside a context that carries its declared names.

## The collapse on `<details>`

From 006.

### R5. The collapse on `<details>`

daisyUI 5 supports the collapse on `<details>` directly: its open-state selectors include `.collapse[open]`, and `summary::-webkit-details-marker` is hidden. The browser gives `<summary>` its keyboard behaviour (Enter and Space toggle) and exposes the disclosure's expanded state. The `name` attribute on `<details>` makes items sharing a name an exclusive group in browsers that support it (Chromium 120+, Safari 17.2+, Firefox 130+).

daisyUI removes `outline` on menu summaries only (`.menu … summary`), not on `.collapse-title`, so the browser's own focus ring should show on a collapse's summary. The accessibility run (R8) confirms it on the real gallery entry. If it does not show, the fix is a `focus-visible` outline utility on the summary.

## The table's caption

From 006.

### R6. A table caption needs an id to name its region

A focusable scrolling wrapper named by the table's caption needs `aria-labelledby` pointing at the caption's id, and a table with no `id` of its own has nothing unique to build one from. `aria-label="{{ caption }}"` is not a substitute: the caption can be a slot holding markup, and a caller's own `aria-label` would then be a second attribute of the same name on the wrapper.

FS-002 (open as #103) adds a `unique_id` simple tag to `daisy_cotton/templatetags/daisy_cotton.py` for the same reason (its research R6). This feature adds the identical function, same name, signature, body and docstring, with the same two tests, so whichever of the two lands second reconciles identical code.

## The timeline connector

From 006.

### R4. The timeline connector

daisyUI's CSS styles `<hr>` inside a timeline item (`.timeline :where(hr){background-color:var(--color-base-300);height:.25rem}`) and places the first and last `hr` of an item at the start and end of the grid. It does nothing to hide a connector before the first item or after the last one: its own examples leave the `<hr>` out of those two items by hand.

A Cotton component cannot know its position among its siblings. So every `<c-timeline.item>` emits both connectors, and each connector hides itself at the ends of the list with a named Tailwind group, `group/item` on the item and `group-first/item:hidden` / `group-last/item:hidden` on its two `hr`s. An unnamed `group` would match any enclosing `.group` on the page. Hidden `hr`s still count for daisyUI's `hr:first-child` / `hr:last-child` placement. Both connectors carry `aria-hidden="true"`, since an `<hr>` is otherwise announced as a separator (FR-032). These are Tailwind utilities written literally in the template, so a host whose Tailwind build scans the package templates generates them, like every other utility the templates already use (spec Assumptions).

## The card inside the modal

From 006.

### R7. The card inside the modal

`modal.html` on main wraps its content in `<c-card>` and forwards `actions`, `footer` and `footer_end` as card slots, with `title`, `icon` and everything else reaching the card through `:attrs`. After US1 the card has no `icon`, `footer` or `footer_end`, and an undeclared `icon` would land on the card root as a raw HTML attribute. The spec's edge case keeps the modal rendering its title, body and actions as before. FS-002 replaces the modal's card entirely, and whichever lands second reconciles the modal (decisions.md, "The card follows daisyUI's structure").

## What daisyUI's CSS does to the accessibility tree

From 007.

### R3. What daisyUI's CSS does to the accessibility tree

Read from the 5.7.46 CSS, since the spec requires that no slot content is hidden from assistive technology (FR-005, FR-020):

| Component | CSS | Effect |
|---|---|---|
| hover gallery | `.hover-gallery>*{opacity:0}`, first child `opacity:1` | Every image stays in the accessibility tree. Opacity does not remove content. |
| text rotate | `.text-rotate{overflow:hidden;height:1lh}`, the inner span animated with `translate` | Every line stays in the tree. The lines are grid items of the inner span. Whether a screen reader reads them as separate lines or one run is checked in the browser (R7). |
| diff | `.diff{overflow:hidden}`, the items clipped by the resizer's width | Both items stay in the tree whatever the resizer's position. |
| diff, keyboard | `.diff:focus-visible .diff-resizer{min-width:95cqi}`, `.diff:has(.diff-item-1:focus-visible) .diff-resizer{min-width:5cqi}` | daisyUI 5.7 gives the diff a keyboard behaviour: focusing the figure shows the first item almost fully, focusing the first item shows the second. That is what the two `tabindex="0"`s in its markup are for. |
| hover 3D | eight zones positioned over the content, `z-index:1` | The zones are empty `<div>`s. They carry nothing to announce, and `aria-hidden="true"` keeps them out of the tree (FR-023). |
| countdown | `.countdown>*{visibility:hidden}`, its `::before`/`::after` `visibility:visible` with `content` holding the strings `00` to `99` | **Risk.** The element carrying `aria-live` and `aria-label` is `visibility:hidden`, and the digits are drawn by generated content listing every number. Browsers drop `visibility:hidden` elements from the accessibility tree, so the label may never be read, and generated content can be. US3-2 is checked in the browser (R7). The spec now hides the animated number and adds a visually hidden copy of the value (decisions D12). |

### R4. daisyUI's diff markup carries `role="img"`

daisyUI's diff example puts `role="img"` on both items. An element with role `img` exposes no children: the `<img alt>` or the text inside is replaced by the element's own name, and these divs have none. That would hide both items' content from assistive technology, which FR-005 and FR-020 forbid. FR-019 takes "any further attributes daisyUI's documented diff markup carries", and the stricter requirements rule this one out. The diff emits both `tabindex="0"`s and no `role`.

## The gallery

From 007.

### R6. The gallery shows one preview per component

Gallery 1.0.0 builds each entry's preview as one tag of that component, with the annotated props and slots inside it (`core/preview/tag_builder.py:27-72`). A prop's `example:` is parsed and never used (`core/annotations.py:227`), so a preview carries only declared defaults: a carousel preview cannot carry an `aria-label` unless the carousel declares one with a default. `@trigger` content is placed inside the tag, before the slots, so it cannot put markup beside the component either. 001's FR-001 rules out a demo page of the project's own.

So a scenario that needs more than one instance, or markup beside the component, is shown the way FS-005 showed its accordion groups: inside the slot example of a component that holds free markup, where an application would write it, with the component's own `@description` naming that entry.

### R8. Gallery images

The existing slot examples use `src="..."`, which draws a broken image. The carousel, hover gallery, hover 3D card and diff exist to show images, and the hover gallery needs images of one size to work at all. Their examples use daisyUI's own stock images from `https://img.daisyui.com/images/stock/`, the images daisyUI's documentation uses for these components. The demo already loads daisyUI itself from a CDN, so this adds no new kind of dependency, and the package ships nothing that references them outside annotations.

## Checking accessibility in the browser

From 006.

### R8. The accessibility check runs against the running gallery

As 004's research R8 and 005's research R9: Playwright and Chromium are available locally, and CI has no browser step. The check runs once when the pull request is reviewed, with axe-core loaded into each touched gallery preview, plus a scripted keyboard walk: the collapse (Tab to the summary, focus ring visible, Enter expands and `expanded` reads true, Enter collapses), the accordion (opening a second item closes the first; a second group is unaffected), and the table (Tab reaches the wrapper, its focus indicator is visible, ArrowRight scrolls it; if no indicator shows, the same `focus-visible` outline remedy as R5). The accordion walks run against the card entry, which holds the two groups (plan "Compositions"). The suite asserts what rendered markup can show: elements, classes, roles, names, `aria-*`, `tabindex`, `open`, `name`.

From 007.

### R7. The browser checks

As 006's research R8: Playwright and Chromium are available locally, and CI has no browser step. The check runs once when the pull request is reviewed, against the running gallery: axe-core on each touched entry, plus scripted checks.

- **Carousel**: Tab reaches the carousel, a focus indicator is visible, ArrowRight scrolls it (`scrollLeft` grows). If no indicator shows, the remedy is a `focus-visible` outline utility on the root, as FS-005's collapse needed.
- **Countdown**: the accessibility snapshot of a countdown exposes its number, and after a script sets `--value`, the text and `aria-label`, the live region's content changes (R3 risk).
- **Diff**: the accessibility snapshot contains both items' alt text and text. Tab to the figure, then to the first item, changes the resizer's width.
- **Hover gallery**: the snapshot contains every image's alt text.
- **Hover 3D**: the snapshot contains the content and nothing from the eight zones.
- **Text rotate**: the snapshot contains every line, in order.

The suite asserts what rendered markup can show: elements, classes, roles, names, `aria-*`, `tabindex`, `style`, element order.
