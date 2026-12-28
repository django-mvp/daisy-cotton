# FS-005: Displaying content

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer gets daisyUI's data display components as Cotton components: `<c-card>`, `<c-table>`, `<c-badge>`, `<c-collapse>` and the `<c-accordion>` built on it, `<c-avatar>` and `<c-avatar.group>`, `<c-stat>` and `<c-stat.group>`, `<c-list>` and `<c-list.row>`, `<c-timeline>` and `<c-timeline.item>`, `<c-kbd>`, `<c-status>`, `<c-carousel>` and `<c-carousel.item>`, `<c-chat>`, `<c-countdown>`, `<c-diff>`, `<c-hover-gallery>`, `<c-hover-3d>` and `<c-text-rotate>`. Each emits the markup and classes daisyUI documents, takes daisyUI's own names for its modifiers, renders only the parts it is given, and takes the content the developer writes, never a queryset or a list of values. None ships a script: the collapse and the accordion open through `<details>`, and the carousel, the countdown and the hover and rotation effects are daisyUI's CSS. The person using the page gets a wide table and a carousel they can reach and scroll from the keyboard, each named; a collapse and accordion that open from the keyboard and report whether they are open; a status dot, an avatar and a countdown that a screen reader reads by their meaning rather than their look; and every image, line and item behind a pointer effect still within a screen reader's reach. daisyUI's aura gets no component: it only decorates another component.

## User stories

### US-1 — A developer groups content in a card — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-card title="Plan">Body</c-card>`, **When** it renders, **Then** the root carries `card`, the body sits in `card-body`, and "Plan" is an `<h2>` carrying `card-title` at the top of the body.
2. **Given** a `title` slot holding an icon and a badge, **When** it renders, **Then** the slot content fills the `card-title` heading.
3. **Given** an `actions` slot, **When** it renders, **Then** its content sits in `card-actions` at the foot of the body.
4. **Given** a `figure` slot, **When** it renders, **Then** its content sits in a `<figure>` before the body.
5. **Given** `size="sm"`, **When** it renders, **Then** the root carries `card-sm`, and each of `xs`–`xl` maps to its daisyUI class.
6. **Given** `border`, `dash`, `side` or `image-full`, **When** it renders, **Then** the root carries `card-border`, `card-dash`, `card-side` or `image-full`; **Given** `side="sm"`, **Then** it carries `sm:card-side` instead.
7. **Given** `class="bg-base-100 shadow-sm w-96"` and `content_class="gap-4"`, **When** it renders, **Then** the root's one class list holds `card` and the caller's classes, the body's holds `card-body` and `gap-4`, and the card adds no surface colour or shadow of its own.
8. **Given** a card with no title, figure or actions, **When** it renders, **Then** it emits only the root and the body, with no empty heading, figure or actions row.
9. **Given** the card's gallery entry, **When** a developer opens it, **Then** every size, both border styles, the side and image-full layouts, a figure and an actions row can be chosen and are shown.

### US-2 — A developer shows tabular data in a table — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-table caption="Invoices">` with a header row and body rows in its slot, **When** it renders, **Then** a wrapper carrying `overflow-x-auto` holds a `<table>` carrying `table`, the caption renders as the table's `<caption>`, and the slot content follows it inside the table.
2. **Given** a caption, **When** the table renders, **Then** the wrapper carries `role="region"`, `tabindex="0"` and an `aria-labelledby` naming the caption's id, and two tables on one page get different caption ids.
3. **Given** no caption and `aria-label="Invoices"`, **When** it renders, **Then** the wrapper carries that label.
4. **Given** a `caption` slot instead of the attribute, **When** it renders, **Then** the slot content fills the `<caption>`.
5. **Given** `zebra`, `pin-rows` or `pin-cols`, **When** it renders, **Then** the table carries `table-zebra`, `table-pin-rows` or `table-pin-cols`, and the attribute itself never reaches the markup.
6. **Given** `size="xs"`, **When** it renders, **Then** the table carries `table-xs`, and each of `xs`–`xl` maps to its daisyUI class.
7. **Given** `class="mt-4"` and `content_class="w-full"`, **When** it renders, **Then** `mt-4` joins the wrapper's class list and `w-full` the table's.
8. **Given** the table's gallery entry, **When** a developer opens it, **Then** every size, zebra rows, pinned rows and pinned columns can be chosen, and the example's header cells carry `scope`.

### US-3 — A keyboard user reaches a wide table and scrolls it — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a table wider than the screen, **When** a keyboard user presses Tab, **Then** focus reaches the table's scrolling region with a visible focus indicator.
2. **Given** focus on the region, **When** the user presses the arrow keys, **Then** the table scrolls sideways.
3. **Given** a table named by its caption, **When** a screen-reader user reaches the region, **Then** it is announced with the caption as its name.

### US-4 — A developer marks an item with a badge — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-badge variant="success" size="sm" soft>Paid</c-badge>`, **When** it renders, **Then** it is a `<span>` carrying `badge`, `badge-success`, `badge-sm` and `badge-soft`, with "Paid" as its content.
2. **Given** `text="New"` and slot content, **When** it renders, **Then** "New" comes first, then the slot.
3. **Given** each of the eight colours, the five sizes from `xs` to `xl`, and each of `outline`, `dash`, `soft` and `ghost`, **When** the badge renders, **Then** each gives its daisyUI class.
4. **Given** a badge inside a `<c-button>`, **When** it renders, **Then** the result is valid HTML, with no block element inside the button.
5. **Given** `class="ms-2"` and `data-test="x"`, **When** it renders, **Then** `ms-2` is in the badge's one class list and `data-test="x"` is on the badge.
6. **Given** the badge's gallery entry, **When** a developer opens it, **Then** every colour, size and style can be chosen, and an empty badge and a badge inside a button are shown.

### US-5 — A developer hides detail behind a collapse, or groups collapses into an accordion — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-collapse title="Details">Content</c-collapse>`, **When** it renders, **Then** it is a `<details>` carrying `collapse`, a `<summary>` carrying `collapse-title` holds "Details", and the content sits in `collapse-content`.
2. **Given** a `title` slot, **When** it renders, **Then** the slot content fills the summary.
3. **Given** `arrow` or `plus`, **When** it renders, **Then** the root carries `collapse-arrow` or `collapse-plus`.
4. **Given** `open`, **When** it renders, **Then** the `<details>` carries the native `open` attribute, and neither `collapse-open` nor `collapse-close` is ever written.
5. **Given** `<c-accordion name="faq" title="Shipping">`, **When** it renders, **Then** it is drawn by `<c-collapse>`, the `<details>` carries `name="faq"`, and `arrow`, `plus`, `open`, `class`, the title (attribute or slot) and the default slot all reach the collapse.
6. **Given** three accordion items named `faq` and two named `returns`, **When** they render, **Then** each `<details>` carries its own group's name.
7. **Given** the gallery entries, **When** a developer opens them, **Then** the collapse's plain, arrow and plus styles and an item open by default can be chosen, and the card's entry shows two working accordion groups, one plain and one bordered.

### US-6 — A keyboard user expands and collapses a collapse and hears whether it is open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered collapse, **When** a keyboard user tabs to its title, **Then** a visible focus ring shows on it.
2. **Given** focus on the title, **When** the user presses Enter or Space, **Then** the collapse expands and is announced as expanded; pressing again collapses it.
3. **Given** a collapse rendered with `open`, **When** the page loads, **Then** it is expanded, and the user can still collapse it.
4. **Given** a collapsed item, **When** a screen-reader user moves through the page, **Then** the hidden content is not read until the item is expanded.

### US-7 — A user opens one accordion item and the open one closes — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** three `<c-accordion name="faq">` items, **When** the user opens one and then another, **Then** the first closes, so at most one is open.
2. **Given** two accordion groups with different names on one page, **When** the user opens an item in one, **Then** the other group is unaffected.
3. **Given** a browser that does not group `<details>` by name, **When** the user opens two items, **Then** both open and close normally, and both can be open at once.

### US-8 — A developer shows a person with an avatar, or several in a group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-avatar src="/p.jpg" alt="Ada Lovelace">`, **When** it renders, **Then** the root carries `avatar` and holds an image frame holding an `<img>` with that source and alt text, and the root carries no `avatar-placeholder`.
2. **Given** `placeholder="AL"` and no `src`, **When** it renders, **Then** the root carries `avatar-placeholder` and the frame shows "AL".
3. **Given** neither `src` nor `placeholder`, **When** it renders, **Then** the root carries `avatar-placeholder` and the frame shows a silhouette.
4. **Given** `online` or `offline`, **When** it renders, **Then** the root carries `avatar-online` or `avatar-offline`.
5. **Given** no `content_class`, **When** it renders, **Then** the frame carries `w-12 rounded-full`, plus `bg-neutral text-neutral-content` when there is no `src`; **Given** `content_class="w-24 rounded-xl"`, **Then** the frame carries those classes instead of the defaults.
6. **Given** `class` and other attributes, **When** it renders, **Then** the classes join the root's class list and the attributes land on the root.
7. **Given** `<c-avatar.group class="-space-x-6">` holding three avatars, **When** it renders, **Then** the root carries `avatar-group` and `-space-x-6` in one class list, with the avatars inside, and other attributes land on it.
8. **Given** the gallery entries, **When** a developer opens them, **Then** photo, placeholder and silhouette avatars, both indicators, several widths and shapes, and an overlapping group are shown.

### US-9 — A screen-reader user hears an avatar only when it is the one thing naming the person — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** an avatar with a photo and `alt="Ada Lovelace"`, **When** a screen reader reaches it, **Then** it reads "Ada Lovelace".
2. **Given** an avatar with a photo and no `alt`, **When** a screen reader reaches it, **Then** the image's empty `alt` marks it as decorative and it is skipped.
3. **Given** an avatar with neither photo nor placeholder, **When** a screen reader reaches it, **Then** the silhouette is hidden from it.

### US-10 — A developer shows key figures in a row of stats — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-stat title="Downloads" value="31K" desc="Jan 1st – Feb 1st">`, **When** it renders, **Then** it carries `stat`, and the three texts sit in `stat-title`, `stat-value` and `stat-desc`, in that order.
2. **Given** `title`, `value` or `desc` slots, **When** it renders, **Then** the slot content fills the matching part.
3. **Given** a `figure` slot, **When** it renders, **Then** the content sits in `stat-figure`, before the title.
4. **Given** an `actions` slot, **When** it renders, **Then** the content sits in `stat-actions`.
5. **Given** a stat with no description, figure or actions, **When** it renders, **Then** no empty part is emitted; **Given** `:value="0"`, **Then** `stat-value` holds 0.
6. **Given** `<c-stat.group>` holding stats, **When** it renders, **Then** the root carries `stats` with the stats inside.
7. **Given** `vertical` or `horizontal`, **When** the group renders, **Then** it carries `stats-vertical` or `stats-horizontal`; **Given** `vertical horizontal="lg"`, **Then** it carries `stats-vertical` and `lg:stats-horizontal`.
8. **Given** the gallery entries, **When** a developer opens them, **Then** stats with a figure, with actions and with descriptions are shown, and the group's vertical and horizontal layouts can be chosen.

### US-11 — A developer shows rows of people, files or songs in a list — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-list>` holding `<c-list.row>` items, **When** it renders, **Then** it is a `<ul>` carrying `list`, and each row is an `<li>` carrying `list-row`.
2. **Given** `class` and other attributes on the list or a row, **When** it renders, **Then** the classes join that element's one class list and the attributes land on it.
3. **Given** the list's documentation, **When** a developer wants a column other than the second to fill the row, or a column to wrap onto its own line, **Then** it shows `list-col-grow` and `list-col-wrap` on the row's children.
4. **Given** the gallery entries, **When** a developer opens them, **Then** a list with images, text and icon-only actions, each with an accessible name, is shown, along with the grow and wrap examples.

### US-12 — A developer shows events in order on a timeline — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-timeline>` holding items, **When** it renders, **Then** it is a `<ul>` carrying `timeline`, and each item is an `<li>`.
2. **Given** `<c-timeline.item start="1984" end="First Macintosh">` with a `middle` slot, **When** it renders, **Then** the texts sit in `timeline-start` and `timeline-end` and the slot content in `timeline-middle`, and `start` and `end` slots fill their parts the same way.
3. **Given** `start`, `end` or `middle` left out, **When** the item renders, **Then** that part is not emitted.
4. **Given** `box`, **When** the item renders, **Then** the end part carries `timeline-box`; **Given** `box="start"`, **Then** the start part carries it instead.
5. **Given** `vertical`, `horizontal`, `compact` or `snap-icon`, **When** the timeline renders, **Then** it carries `timeline-vertical`, `timeline-horizontal`, `timeline-compact` or `timeline-snap-icon`, and `horizontal="md"` gives `md:timeline-horizontal`.
6. **Given** `class` and other attributes on the timeline or an item, **When** it renders, **Then** the classes join that element's class list and the attributes land on it.
7. **Given** the gallery entries, **When** a developer opens them, **Then** boxed events with an icon on the line are shown, and the vertical, horizontal, compact and snap-icon layouts can be chosen.

### US-13 — A user follows one line from a timeline's first event to its last — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** three items, **When** they render, **Then** a connector line joins consecutive events and does not extend past the first or the last.
2. **Given** the same timeline, **When** a screen-reader user reads it, **Then** no separator is announced between the events.

### US-14 — A developer shows a keyboard shortcut in key caps — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-kbd size="sm">K</c-kbd>`, **When** it renders, **Then** it is a `<kbd>` carrying `kbd` and `kbd-sm`, and each of `xs`–`xl` maps to its daisyUI class.
2. **Given** `<c-kbd text="Ctrl">` with slot content, **When** it renders, **Then** "Ctrl" comes first, then the slot.
3. **Given** `class` and other attributes, **When** it renders, **Then** the classes join the `<kbd>`'s class list and the attributes land on it.
4. **Given** the gallery entries, **When** a developer opens them, **Then** every size can be chosen, and the table's entry shows a key combination.

### US-15 — A developer marks something online, busy or failing with a status dot — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-status variant="success" size="lg">`, **When** it renders, **Then** it is an empty `<span>` carrying `status`, `status-success` and `status-lg`, and each of the eight colours and the five sizes maps to its daisyUI class.
2. **Given** `class` and other attributes, **When** it renders, **Then** the classes join the dot's class list and the attributes land on it.
3. **Given** the gallery entries, **When** a developer opens them, **Then** every colour and size can be chosen, and the table's entry shows a dot beside visible text.

### US-16 — A screen-reader user hears what a status dot means — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-status variant="success" label="Online">`, **When** a screen reader reaches it, **Then** it is an image named "Online".
2. **Given** a status dot with no `label` beside the word "Online", **When** a screen reader reads the line, **Then** the dot is hidden from it and "Online" is read once.

### US-17 — A developer shows images or cards in a carousel — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-carousel aria-label="Photos">` with three `<c-carousel.item>` children, **When** it renders, **Then** the root carries `carousel`, `role="region"`, `tabindex="0"`, the translatable `aria-roledescription` "carousel" and the name "Photos", and each child carries `carousel-item`, `role="group"` and the translatable roledescription "slide".
2. **Given** `snap="center"`, **When** it renders, **Then** the root carries `carousel-center`, and `start` and `end` map to `carousel-start` and `carousel-end`.
3. **Given** `vertical` or `horizontal`, **When** it renders, **Then** the root carries `carousel-vertical` or `carousel-horizontal`; **Given** `horizontal="md"`, **Then** it carries `md:carousel-horizontal`.
4. **Given** `<c-carousel.item id="slide2" class="w-full">`, **When** it renders, **Then** the id and the class land on the slide, so a link to `#slide2` scrolls to it.
5. **Given** a carousel with one slide, **When** it renders, **Then** it is still a focusable, named region; **Given** no `aria-label`, **Then** it writes none.
6. **Given** the gallery entries, **When** a developer opens them, **Then** each snap alignment and direction can be chosen, the carousel's own entry shows full-width slides with daisyUI's previous and next links built with `<c-button href>`, the `mockup.browser` entry shows a named carousel with its row of indicator links, and every image carries alt text.

### US-18 — A keyboard user moves through a carousel that has no previous or next buttons — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered carousel, **When** a keyboard user presses Tab, **Then** focus reaches it with a visible focus indicator.
2. **Given** focus on the carousel, **When** the user presses the arrow keys, **Then** it scrolls through the slides.
3. **Given** a carousel named "Photos", **When** a screen-reader user reaches it, **Then** it is announced as a carousel named "Photos", and each slide as a slide.

### US-19 — A developer shows a conversation in chat bubbles — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-chat>Hello</c-chat>`, **When** it renders, **Then** the root carries `chat` and `chat-start`, and "Hello" sits in an element carrying `chat-bubble`.
2. **Given** `placement="end"`, **When** it renders, **Then** the root carries `chat-end` in place of `chat-start`.
3. **Given** `variant="primary"`, **When** it renders, **Then** the bubble carries `chat-bubble-primary`, and each of the eight colours maps to its daisyUI class.
4. **Given** `image`, `header` and `footer` slots, **When** it renders, **Then** their content sits in `chat-image`, `chat-header` and `chat-footer`; a slot not given emits no element, and with none given only the root and the bubble render.
5. **Given** `<c-avatar>` in the `image` slot, **When** it renders, **Then** the avatar is drawn by `<c-avatar>` inside `chat-image`.
6. **Given** `class="mt-2" data-id="7"`, **When** it renders, **Then** both land on the root.
7. **Given** the gallery entries, **When** a developer opens them, **Then** both placements and every colour can be chosen, and the `mockup.window` entry shows a two-sided conversation with avatars, the speakers' names, times and a delivery status.

### US-20 — A developer shows a number that animates when it changes — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-countdown value="42">`, **When** it renders, **Then** it is a `<span>` carrying `countdown` wrapping one `<span>` whose `style` sets `--value:42;`, whose text is `42` and which carries `aria-hidden="true"`, followed, outside it, by a visually hidden `<span>` holding `42`.
2. **Given** `<c-countdown />`, **When** it renders, **Then** the value is 0.
3. **Given** `value="1000"` or `value="abc"`, **When** it renders, **Then** the value appears as given in all three places with no error, and the description says daisyUI animates only 0 through 999.
4. **Given** a value holding a quote or an angle bracket, **When** it renders, **Then** it is escaped and cannot close the `style` attribute or add markup.
5. **Given** `class="font-mono text-4xl"` and other attributes, **When** it renders, **Then** they land on the root, once.
6. **Given** a countdown, **When** it renders, **Then** no element carries `aria-live` or `aria-label`.
7. **Given** the countdown's description, **When** a developer wants a live timer, **Then** it says a screen reader reads the number as rendered and names what a script updates together: the `--value` variable, the visible text and the hidden copy.
8. **Given** the gallery entries, **When** a developer opens them, **Then** a single value is shown, and the hero's entry shows a days, hours, minutes and seconds clock of four labelled countdowns.

### US-21 — A screen-reader user hears a countdown's number, not its animation — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-countdown value="42">`, **When** a screen reader reads it, **Then** it reads 42, and not daisyUI's lists of digits.
2. **Given** a countdown a project's script animates, **When** the number changes, **Then** nothing is announced; the screen reader reads the number present when it reaches it.

### US-22 — A developer compares two images or two pieces of content with a diff — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-diff aria-label="Before and after">` with `item_1` and `item_2` slots, **When** it renders, **Then** it is a `<figure>` carrying `diff` and `tabindex="0"`, containing `diff-item-1` (carrying `tabindex="0"`), `diff-item-2` and an empty `diff-resizer`, in that order, with each slot's content in its item.
2. **Given** `class="aspect-16/9"` and other attributes, **When** it renders, **Then** they land on the figure, which is how daisyUI keeps the aspect ratio.
3. **Given** a diff, **When** it renders, **Then** no element carries `role="img"` or `aria-hidden`; **Given** no `aria-label`, **Then** none is written.
4. **Given** the diff's description, **When** a developer reads it, **Then** it says dragging the resizer needs a pointer, and how a keyboard user sees each item.
5. **Given** the gallery entries, **When** a developer opens them, **Then** an image comparison with alt text on both images is shown, and the `mockup.browser` entry shows a text comparison.

### US-23 — A keyboard user reveals each side of a comparison without dragging — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered diff, **When** a keyboard user tabs to it, **Then** the first item shows almost in full.
2. **Given** focus on the diff, **When** the user presses Tab again, **Then** focus moves to the first item and the second item shows almost in full.

### US-24 — A developer shows a picture that pages through its images under the pointer — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-hover-gallery class="max-w-60">` with four `<img>` elements, **When** it renders, **Then** it is a `<figure>` carrying `hover-gallery` and `max-w-60`, holding the four images in order, and adds no width class of its own.
2. **Given** other attributes, **When** it renders, **Then** they land on the figure, and neither the figure nor any image carries `aria-hidden`.
3. **Given** the hover gallery's description, **When** a developer reads it, **Then** it gives daisyUI's rules: at most ten images, all the same size, and a maximum width on the gallery.
4. **Given** the gallery entries, **When** a developer opens them, **Then** a stand-alone hover gallery is shown, and the card's entry shows one in its figure, with alt text on every image.

### US-25 — A developer makes a card or image tilt toward the pointer — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-hover-3d>` with a `<figure>` in its slot, **When** it renders, **Then** it is a `<div>` carrying `hover-3d` whose first child is the slot content and whose next eight children are empty `<div>` elements carrying `aria-hidden="true"`, whatever whitespace surrounds the slot.
2. **Given** `href="/cards/1"`, **When** it renders, **Then** the root is an `<a>` with that `href` and the `hover-3d` class; without `href` it is a `<div>` with no `href`.
3. **Given** `class` and other attributes, **When** it renders, **Then** they land on the root.
4. **Given** the hover 3D card's description, **When** a developer reads it, **Then** it gives daisyUI's rule that the content is one element with no buttons, links or inputs, and says a linked card takes its name from the content's text or image alt, or from `aria-label`.
5. **Given** the gallery entries, **When** a developer opens them, **Then** an image is shown, and the `mockup.browser` entry shows a linked card wrapping a `<c-card>`.

### US-26 — A developer cycles one word of a headline through alternatives — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-text-rotate>` with three `<span>` lines in its slot, **When** it renders, **Then** it is a `<span>` carrying `text-rotate` wrapping one inner `<span>` that holds the three lines in order.
2. **Given** `class="text-7xl"` and `content_class="justify-items-center"`, **When** it renders, **Then** the first lands on the root and the second on the inner span, which is how daisyUI centres the lines; without `content_class` the inner span has no `class` attribute.
3. **Given** a text rotate, **When** it renders, **Then** no element carries `aria-hidden`.
4. **Given** the text rotate's description, **When** a developer reads it, **Then** it gives daisyUI's limit of six lines, how to change the ten-second loop with a `duration-*` class, and that the rotation pauses only under a pointer, so rotating text should never be the only place information appears.
5. **Given** the gallery entries, **When** a developer opens them, **Then** lines coloured from the semantic palette are shown, and the hero's entry shows a large centred rotating heading and a rotating word inside a sentence.

### US-27 — A user sees the hover, tilt and rotation effects as the pointer moves — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a hover gallery, **When** the pointer moves across it horizontally, **Then** the images appear in turn, and when the pointer leaves, the first image shows.
2. **Given** a hover 3D card, **When** the pointer moves over it, **Then** the content tilts toward the pointer.
3. **Given** a text rotate on screen, **When** the user watches it, **Then** the lines show one at a time in a loop, and the loop pauses while the pointer is over it.
4. **Given** a diff, **When** the user drags its resizer, **Then** more of one item and less of the other shows.

### US-28 — A screen-reader user reads every image, line and item behind a pointer effect — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a hover gallery of images with alt text, **When** a screen reader reads it, **Then** every image is announced, not only the one showing.
2. **Given** a text rotate, **When** a screen reader reads it, **Then** every line is read, in order.
3. **Given** a diff named "Before and after", **When** a screen reader reads it, **Then** it announces the name and the content of both items, wherever the resizer sits.
4. **Given** a hover 3D card, **When** a screen reader reads it, **Then** only the content is exposed, and nothing from the eight hover zones.

## Behaviour

### Conventions

- Every component here follows the conventions in FS-001: the attribute vocabulary, `class` merged into the root element's own class list, other attributes passed through to the root element, colour from the semantic palette, translatable text, no script of its own, composition through Cotton components, and every declared name given a default so nothing is read from the page's context. `badge`, `kbd` and `status` emit no whitespace around themselves, so they can sit inside a sentence.
- Particular here: an inner surface takes extra classes through `content_class` (the card's body, the table's `<table>`, the avatar's frame, the text rotate's inner span). A part daisyUI names, such as `card-title`, `stat-value`, `timeline-end` or `chat-header`, is filled by an attribute or a named slot of the same name, and a part given neither is not emitted. A modifier daisyUI shows with a responsive prefix (the card's `side`, `vertical` and `horizontal` on the stat group, the timeline and the carousel) takes the bare attribute or a breakpoint, as FS-001 describes. `image-full`, `pin-rows`, `pin-cols` and `snap-icon` are declared with their hyphens, so they never reach the markup as raw attributes.
- A component never makes up a name only the caller knows: the table's and the carousel's region, the diff's figure, a status dot, an avatar's `alt`, a linked hover 3D card. Each description says to give one.

### Card

- `<c-card>` renders a `<div class="card">` holding, in order, a `<figure>` when `figure` is given, then a `card-body` holding an `<h2 class="card-title">` when `title` is given, the default slot, and a `card-actions` row when `actions` is given. `title`, `figure` and `actions` are each an attribute or a named slot; an icon or a badge in the heading goes in the `title` slot, and a heading that is only an icon needs an accessible name of its own, as the slot's description says. An image in the figure needs its own alt text, which the card cannot supply.
- It takes `size` (`xs`–`xl`), the booleans `border`, `dash` and `image-full`, and `side`, the bare attribute or a breakpoint (`card-side`, `sm:card-side`). `content_class` adds classes to the body, so `content_class="p-0"` gives a body with no padding.
- The card adds no surface colour or shadow: a project gives `bg-base-100 shadow-sm`, or its own, through `class`, as daisyUI's examples do.

### Table

- `<c-table>` renders a `<div class="overflow-x-auto" tabindex="0" role="region">` holding a `<table class="table">`, whose first child is a `<caption>` when `caption` is given (attribute or slot), followed by the default slot. The caller writes `<thead>`, `<tbody>`, rows and cells; header cells take `scope`.
- The wrapper is the root: `class` and every other attribute land on it, and the `<table>` takes `content_class`. It is a Tab stop even when the table fits, the cost of letting a keyboard user scroll one that does not.
- With a caption, the wrapper's `aria-labelledby` names the caption's id, made for this render by the `unique_id` tag (FS-001). Without one, a caller's `aria-label` names it; with neither, the region is unnamed, and the description asks for one.
- `size` (`xs`–`xl`), `zebra`, `pin-rows` and `pin-cols` give their `table-*` classes on the `<table>`. `pin-rows` does nothing without a `<thead>`, and `pin-cols` nothing without row header cells; their descriptions say so.

### Badge

- `<c-badge>` renders a `<span class="badge">` holding `text` then the default slot, so it is valid inside a button. It takes `variant` (`neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning`, `error`), `size` (`xs`–`xl`) and the style booleans `outline`, `dash`, `soft` and `ghost`.

### Collapse and accordion

- `<c-collapse>` renders daisyUI's collapse on `<details>`: a `<details class="collapse">` holding a `<summary class="collapse-title">` with `title` (attribute or slot) and a `collapse-content` holding the default slot. The browser opens and closes it on a click, Enter and Space, reports whether it is expanded, and keeps the collapsed content out of view and out of the accessibility tree until it is expanded.
- The summary carries a `focus-visible` outline, because daisyUI draws no focus ring on it.
- `arrow` and `plus` give `collapse-arrow` and `collapse-plus`. `open` writes the native `open` attribute: the item starts expanded and still closes when the user asks. daisyUI's `collapse-open` and `collapse-close`, which lock the state, are not offered; a project that wants one passes it through `class`.
- `name` is not declared on the collapse and passes through to `<details>`. A title is expected: with neither attribute nor slot the summary is empty and unnamed, and the description says so.
- `<c-accordion>` is one item, drawn by `<c-collapse>`, that requires `name`. Items sharing a name form one group in which the browser closes the open item when another opens. A Cotton parent cannot hand a name to the items in its slot, so there is no group wrapper; stacking or joining the items is the caller's layout. An item given no name belongs to no group. A browser without grouped `<details>` lets more than one stay open, and if two items in a group are rendered `open` the browser picks one; the description says to open at most one.

### Avatar and avatar group

- `<c-avatar>` renders a `<div class="avatar">` holding an image frame. The frame holds an `<img>` when `src` is given, the `placeholder` text in a `<span>` when it is not, and a silhouette, an SVG hidden from assistive technology, when neither is given. Every avatar without `src` carries `avatar-placeholder`, which centres the frame's content.
- `alt` defaults to empty, marking the photo decorative, which is right beside the person's name; the description says to give `alt` when the avatar is the only thing identifying the person.
- The frame defaults to `w-12 rounded-full`, plus `bg-neutral text-neutral-content` when there is no `src`. `content_class` replaces those defaults rather than adding to them, and is how width, shape and placeholder colour are set: daisyUI has no avatar size or colour modifier, so the avatar takes no `size` or `variant`.
- `online` and `offline` give `avatar-online` and `avatar-offline`. The package resolves no URL: the caller passes the resolved `src`.
- `<c-avatar.group>` renders a `<div class="avatar-group">` holding the default slot. The overlap between avatars (`-space-x-6`, as daisyUI's examples use) goes through `class`; it is Tailwind's class, so the project's Tailwind build must see it.

### Stat and stat group

- `<c-stat>` renders a `<div class="stat">` holding, in order and each only when given, `stat-figure`, `stat-title`, `stat-value`, `stat-desc` and `stat-actions`, each filled by the attribute or the named slot of the same name. A value of 0 renders; formatting a number is the caller's job.
- `<c-stat.group>` renders a `<div class="stats">` holding the stats. A stat is always placed in a group, even alone, because daisyUI styles it there. `vertical` and `horizontal` give `stats-vertical` and `stats-horizontal`, each bare or from a breakpoint, so `vertical horizontal="lg"` stacks the stats on small screens and lays them in a row from `lg` up.

### List and list row

- `<c-list>` renders a `<ul class="list">` and `<c-list.row>` an `<li class="list-row">`, each holding its default slot. Neither declares anything for daisyUI's column classes: a row's own children take `list-col-grow`, to fill the row in place of the second column, or `list-col-wrap`, to wrap onto its own line, through their own `class`, as the row's description shows.

### Timeline and timeline item

- `<c-timeline>` renders a `<ul class="timeline">` holding the items. It takes `vertical` and `horizontal` (each bare or a breakpoint) and the booleans `compact` and `snap-icon`.
- `<c-timeline.item>` renders an `<li>` holding, each only when given, `timeline-start`, `timeline-middle` and `timeline-end`, filled by the attribute or the named slot of the same name. `box` puts `timeline-box` on the end part, and `box="start"` on the start part, for alternating layouts.
- Every item writes a leading and a trailing `<hr aria-hidden="true">`, so consecutive items share one connector. The item's class list starts with the named Tailwind group `group/item`, and the two connectors carry `group-first/item:hidden` and `group-last/item:hidden`, so the line stops at the first and last item. A named group keeps an enclosing `.group` elsewhere on the page from hiding the connectors.

### Kbd

- `<c-kbd>` renders a `<kbd class="kbd">` holding `text` then the default slot, and takes `size` (`xs`–`xl`). A key combination is several kbds with the text between them.

### Status

- `<c-status>` renders an empty `<span class="status">` and takes `variant` (the eight colours) and `size` (`xs`–`xl`).
- Given `label`, it carries `role="img"` and `aria-label` with that text. Without one it carries `aria-hidden="true"`, on the assumption that text beside it says the same thing, so a word beside a labelled dot would be read twice. Colour alone never carries the meaning, and the description says never to show a dot with neither.

### Carousel and carousel item

- `<c-carousel>` renders a `<div class="carousel">` with `role="region"`, `tabindex="0"` and the translatable `aria-roledescription` "carousel", named by `aria-label`, which it declares, empty, so the gallery shows it. A focused carousel scrolls with the arrow keys in every current browser, which is how a keyboard user moves through it.
- `snap` gives `carousel-start`, `carousel-center` or `carousel-end`; `horizontal` and `vertical` give `carousel-horizontal` and `carousel-vertical`, each bare or from a breakpoint.
- `<c-carousel.item>` renders a `<div class="carousel-item">` with `role="group"` and the translatable roledescription "slide". `id`, `class` (such as `w-full` for a full-width slide) and other attributes land on it.
- The carousel draws no previous, next or indicator buttons. daisyUI builds them as links to each slide's `id`, which the project writes with `<c-button href="#…">`; following one also scrolls the page to the carousel.

### Chat bubble

- `<c-chat>` renders a `<div class="chat">` with a placement class, holding, each only when given, `chat-image` and `chat-header`, then a `chat-bubble` holding the message from the default slot, then `chat-footer`. `image`, `header` and `footer` are each an attribute or a named slot.
- `placement` gives `chat-start` or `chat-end` and defaults to `start`, since daisyUI requires one. `variant` colours the bubble with `chat-bubble-*`.
- An avatar goes in the `image` slot as `<c-avatar>`; the chat copies none of its attributes. The side a bubble sits on is visual only, so the speaker is named in the `header` slot, as the description says.

### Countdown

- `<c-countdown>` renders `<span class="countdown">` wrapping `<span style="--value:N;" aria-hidden="true">N</span>`, followed by `<span class="sr-only">N</span>`. The copy sits after the countdown, not inside it, because daisyUI hides every direct child of `.countdown` and `visibility` is inherited. `class` and every other attribute land on the countdown span.
- `value` defaults to 0 and is rendered as given, escaped, with no check: daisyUI animates 0 through 999. The value must be a number, never unvalidated user input, because a semicolon adds CSS declarations inside the `style` attribute; the description says so.
- Nothing carries `aria-live` or `aria-label`. A screen reader reads the number present when it reaches it. A project that animates the number updates `--value`, the visible text and the hidden copy together, and a project that wants each change announced overrides the component. Zero-padding with daisyUI's `--digits` also needs an override.

### Diff

- `<c-diff>` renders a `<figure class="diff" tabindex="0">`, named by `aria-label` (declared, empty by default), containing `diff-item-1` with `tabindex="0"` holding `item_1`, `diff-item-2` holding `item_2`, and an empty `diff-resizer`. `item_1` and `item_2` are each an attribute or a named slot.
- daisyUI's markup puts `role="img"` on both items; the diff leaves it out, because that role would hide the items' images and text from assistive technology. The two `tabindex="0"`s give the keyboard behaviour daisyUI's CSS defines: focusing the figure shows the first item almost fully, and focusing the first item shows the second.
- Dragging the resizer needs a pointer. Its description says so, and how a keyboard user sees each item.

### Hover gallery

- `<c-hover-gallery>` renders a `<figure class="hover-gallery">` holding the images from the default slot, each with its own `alt`, and sets no width of its own. daisyUI's rules, which the description gives: at most ten images, all the same size, and a maximum width on the gallery. More images, or mixed sizes, render as given; daisyUI shows only the first ten. A decorative image takes `alt=""`.

### Hover 3D card

- `<c-hover-3d>` renders an `<a>` when `href` is given and a `<div>` otherwise, carrying `hover-3d`, whose first child is the default slot and whose next eight children are the empty `<div aria-hidden="true">` zones daisyUI's CSS uses to track the pointer.
- The content must be one element and hold no buttons, links or inputs; content that breaks the rule renders as given. A linked card takes its name from the content's text or image alt, or from `aria-label`.

### Text rotate

- `<c-text-rotate>` renders a `<span class="text-rotate">` wrapping one inner `<span>` that holds the lines from the default slot, each with its own classes. `content_class` adds classes to the inner span, which is how daisyUI centres the lines.
- daisyUI shows up to six lines, one at a time, in a ten-second loop that a `duration-*` class on the root changes; more lines render as given. The loop pauses only while a pointer is over it.

### Pointer effects and motion

- The hover gallery, the hover 3D card, the text rotate and the diff's resizer respond to a pointer, and daisyUI's CSS drives each one. The package ships no CSS or script, so it adds no keyboard equivalent beyond the diff's focus behaviour. What it controls is the markup: every image, line and item stays in the accessibility tree, the elements that exist only for an effect are hidden from it, and each description says what a keyboard or screen-reader user gets.
- Whether the tilt and the rotation respect a user's reduced-motion setting is up to daisyUI's CSS, which the project supplies.

### Documentation and gallery

- Each component and part is annotated for the component gallery (FS-009). The gallery previews one tag of each component, so a scenario that needs several instances or markup beside the component is shown in the example of a component that holds free markup, and the component's description names that entry: two accordion groups and a badge in a button in the card's entry, a key combination and a status dot beside text in the table's, three avatar widths and shapes in the avatar group's, a hover gallery in the card's figure, a named carousel with indicator links, a text diff and a linked hover 3D card in `mockup.browser`'s (FS-008), a conversation in `mockup.window`'s (FS-008), and a countdown clock and two text rotates in the hero's (FS-004).
- Examples that show images use the stock images daisyUI's own documentation uses, and every image in an example has alt text. They appear only in annotations, so the package's rendered output references none of them.
- The carousel's own preview is an unnamed region, because the gallery fills a preview from declared defaults and `aria-label`'s is empty.
- A hyphenated tag is written with an underscore inside another component's example (`<c-hover_gallery>`, `<c-hover_3d>`, `<c-text_rotate>`), because the gallery's linter knows only the template's file name (https://github.com/django-mvp/daisy-cotton/issues/107). A developer writes the hyphenated tag; both render the same.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **The accordion gets a component** although daisyUI builds it from the collapse, because adopters expect one; it is a thin `<c-collapse>` that only adds the required `name`.
- **Aura gets no component**: it only decorates another component, as the theme controller and pagination do.
- **The collapse and the accordion use `<details>`**, the one daisyUI method that reports its state and keeps the content open while the user moves through it with no script. The accordion is one item, grouped by a shared `name`, not a wrapper.
- **`open` sets the initial state and never locks it**; `collapse-open` and `collapse-close` are not attributes.
- **The card follows daisyUI's structure**: figure, body, title and actions. `icon`, `badges`, `footer`, `footer_end`, `tight` and the built-in `bg-base-100 shadow-sm` surface went, and `body_class` became `content_class`.
- **A component adds no utility class a caller might want to change**, since it cannot take one away; the avatar's frame is the exception, with a default that `content_class` replaces.
- **The avatar takes `online` and `offline`, no `size`, `shape` or `variant`, and an empty `alt` by default.** A silhouette is a placeholder too.
- **The table's scrolling wrapper is the root**, focusable and named by the caption; the caller writes the rows.
- **The stat's container is `<c-stat.group>`**, following `avatar` and `avatar.group`.
- **A status dot is named by `label` or hidden**, so colour never carries meaning alone.
- **The carousel draws no previous or next buttons; it is a focusable, named region** with the "carousel" and "slide" roledescriptions. Its alignment is `snap`.
- **The chat's avatar is a slot holding `<c-avatar>`**, and `placement` defaults to `start`.
- **The countdown gives a screen reader the rendered number**: the animated span is hidden, a visually hidden copy follows it, and there is no `aria-live`. Its value defaults to 0 and is never validated.
- **The diff keeps daisyUI's two `tabindex="0"`s and drops its `role="img"`.** Its parts are `item_1` and `item_2`, daisyUI's names.
- **Images and lines are slots, not list attributes**, so each keeps its own `alt` and classes.
- **Scenarios that need several instances are shown in a host entry's example**, since the gallery previews one tag.

## Out of scope

- Aura: excluded. daisyUI uses it only to put a light effect around another component placed inside it; a project wraps the component in `<div class="aura">` with daisyUI's style and size classes, as the README says.
- Any script: animating the countdown and announcing its changes, scripted carousel buttons, keyboard equivalents for the pointer effects, and the reduced-motion handling of daisyUI's CSS are the project's.
- Rendering querysets, model instances or lists of values: excluded, because the components take plain values and the content the caller writes. The table builds no rows from data, and there is no row or cell component, since daisyUI has no row or cell classes.
- daisyUI's other collapse methods (focus, and the checkbox or radio input) and the `collapse-open` and `collapse-close` classes as attributes: excluded, because they cannot report their state or close again without script.
- The conventions every component follows, `<c-icon>`, and the shared tags `variation`, `responsive` and `unique_id`: FS-001.
- A button in a card's actions or around a badge, the links that move a carousel, and the modal (which no longer draws a card): FS-002. Icon-only actions follow FS-001's naming rule.
- A badge pinned to a corner by an indicator, the cards in a stack, and the hero that holds the countdown clock and the text rotate examples: FS-004.
- A loading indicator or tooltip alongside these components: FS-006.
- The `mockup.browser` and `mockup.window` frames that hold the carousel, diff, hover 3D and chat examples: FS-008.
- The gallery, its annotations and its linter: FS-009.

## Code

- `daisy_cotton/templates/cotton/card/index.html` (`<c-card>`)
- `daisy_cotton/templates/cotton/table.html` (`<c-table>`)
- `daisy_cotton/templates/cotton/badge.html` (`<c-badge>`)
- `daisy_cotton/templates/cotton/collapse.html` (`<c-collapse>`), `daisy_cotton/templates/cotton/accordion.html` (`<c-accordion>`)
- `daisy_cotton/templates/cotton/avatar/index.html` (`<c-avatar>`), `daisy_cotton/templates/cotton/avatar/group.html` (`<c-avatar.group>`)
- `daisy_cotton/templates/cotton/stat/index.html` (`<c-stat>`), `daisy_cotton/templates/cotton/stat/group.html` (`<c-stat.group>`)
- `daisy_cotton/templates/cotton/list/index.html` (`<c-list>`), `daisy_cotton/templates/cotton/list/row.html` (`<c-list.row>`)
- `daisy_cotton/templates/cotton/timeline/index.html` (`<c-timeline>`), `daisy_cotton/templates/cotton/timeline/item.html` (`<c-timeline.item>`)
- `daisy_cotton/templates/cotton/kbd.html` (`<c-kbd>`)
- `daisy_cotton/templates/cotton/status.html` (`<c-status>`)
- `daisy_cotton/templates/cotton/carousel/index.html` (`<c-carousel>`), `daisy_cotton/templates/cotton/carousel/item.html` (`<c-carousel.item>`)
- `daisy_cotton/templates/cotton/chat.html` (`<c-chat>`)
- `daisy_cotton/templates/cotton/countdown.html` (`<c-countdown>`)
- `daisy_cotton/templates/cotton/diff.html` (`<c-diff>`)
- `daisy_cotton/templates/cotton/hover_gallery.html` (`<c-hover-gallery>`)
- `daisy_cotton/templates/cotton/hover_3d.html` (`<c-hover-3d>`)
- `daisy_cotton/templates/cotton/text_rotate.html` (`<c-text-rotate>`)
- `daisy_cotton/templatetags/daisy_cotton.py` (`variation`, `responsive`, `unique_id`; FS-001)
- Gallery examples in other components: `daisy_cotton/templates/cotton/hero.html` (FS-004), `daisy_cotton/templates/cotton/mockup/browser.html` and `daisy_cotton/templates/cotton/mockup/window.html` (FS-008)
- Tests: `tests/test_card.py`, `tests/test_table.py`, `tests/test_badge.py`, `tests/test_collapse.py`, `tests/test_avatar.py`, `tests/test_stat.py`, `tests/test_list.py`, `tests/test_timeline.py`, `tests/test_kbd.py`, `tests/test_status.py`, `tests/test_carousel.py`, `tests/test_chat.py`, `tests/test_countdown.py`, `tests/test_diff.py`, `tests/test_hover_gallery.py`, `tests/test_hover_3d.py`, `tests/test_text_rotate.py`, `tests/test_content_display_no_script.py`, `tests/test_animated_display_no_script.py`, and `tests/test_inline_whitespace.py` (badge, kbd, status)
- Docs: `README.md` (*Status*, on aura and pagination), `CHANGELOG.md` (v0.1.0, v0.3.0), `docs/ROADMAP.md` (R5)
