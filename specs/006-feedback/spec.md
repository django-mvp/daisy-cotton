# FS-006: Feedback

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer gets daisyUI's seven feedback components as Cotton components: `<c-alert>`, `<c-loading>`, `<c-progress>`, `<c-radial-progress>`, `<c-skeleton>`, `<c-toast>` and `<c-tooltip>`. Each emits the markup and classes daisyUI documents and takes daisyUI's own names for its modifiers. The alert reports the result of an action and can carry an icon, a title and a dismiss button. Loading, progress and radial progress show that work is under way and how far it has got. The skeleton holds the place of content still arriving. The toast pins alerts to an edge of the screen, and a project shows Django's messages by looping over them into alerts inside a toast. The tooltip gives a component a short hint. None of them ships a script. The alert's dismiss button and its `delay` are the one place in the package that needs Alpine.js, which the host project loads. The person using the page hears each message at the urgency it was given, hears a busy indicator and a progress value by name, never hears a placeholder shape, reaches a tooltip's hint with the keyboard and a screen reader, and dismisses an alert with the pointer or the keyboard.

## User stories

### US-1 — A developer shows a message in an alert — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-alert variant="success" soft>Saved.</c-alert>`, **When** it renders, **Then** it is a `<div role="alert">` carrying `alert`, `alert-success` and `alert-soft`, with "Saved." as its content.
2. **Given** each of the colours `info`, `success`, `warning` and `error`, and each of the styles `soft`, `outline` and `dash`, **When** the alert renders, **Then** each gives its daisyUI class, and two styles given together (`soft` and `outline`) both apply.
3. **Given** `vertical`, **When** it renders, **Then** the alert carries `alert-vertical`; **Given** `vertical horizontal="sm"`, **Then** it carries `alert-vertical` and `sm:alert-horizontal`; **Given** `horizontal="left"`, **Then** no direction class is emitted.
4. **Given** `role="status"`, **When** it renders, **Then** the alert carries `role="status"` and no other role.
5. **Given** `icon="bi bi-check"`, **When** it renders, **Then** `<c-icon>` draws the icon before the content, hidden from assistive technology; **Given** a `variant` and no `icon`, **Then** no icon is drawn; **Given** `class="mt-4"`, **Then** `mt-4` is on the alert and never on its icon.
6. **Given** `title="Trial ending"`, **When** it renders, **Then** the title is a `<p class="font-semibold">` above the message, both inside one `<div>` after any icon, and the alert carries `items-start`; **Given** no `title`, **Then** the markup is unchanged.
7. **Given** `dismissible`, **When** it renders, **Then** a `<c-button type="button">` follows the content, named by the translatable "Dismiss", with its ✕ glyph hidden from assistive technology, and the alert carries the Alpine.js attributes that hide it when the button is activated.
8. **Given** `dismissible delay="4000"`, **When** it renders, **Then** the alert carries an Alpine.js timer that hides it after 4000 milliseconds; **Given** a `delay` that is not a whole number, **Then** no timer is written and the alert stays until dismissed; **Given** `delay` without `dismissible`, **Then** nothing is written for it.
9. **Given** the README, **When** a developer looks up the alert, **Then** it says `dismissible` and `delay` need Alpine.js on the page, that the package does not ship or load it, and that without it the alert renders and reads but cannot be dismissed.
10. **Given** the alert's gallery entry, **When** a developer opens it, **Then** every colour and style and each breakpoint for both directions can be chosen and is shown rendered, and the description says `dismissible` and `delay` need Alpine.js, warns against `delay` on anything the reader must act on, and names the toast's entry, where an alert with an icon and a dismissible alert are shown.

### US-2 — A user dismisses an alert with the pointer or the keyboard — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a dismissible alert on a page that loads Alpine.js, **When** the user clicks its dismiss button, or a keyboard user tabs to it and presses Enter, **Then** the alert disappears; while the button has keyboard focus it shows a focus indicator.
2. **Given** a dismissible alert with a `delay`, **When** that time passes, **Then** the alert disappears whether or not it has been read.
3. **Given** a toast holding several alerts, one of them dismissible, **When** the user dismisses that one, **Then** the others stay where they were.
4. **Given** a dismissible alert on a page without Alpine.js, **When** the user activates the dismiss button, **Then** nothing happens and the message stays readable.

### US-3 — A screen-reader user hears an alert at the urgency it was given, and its dismiss button by name — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** an alert with no `role`, **When** it appears, **Then** a screen reader announces it at once, as daisyUI's `role="alert"` asks; **Given** `role="status"`, **Then** it is announced politely.
2. **Given** an alert with an icon, **When** a screen reader reads it, **Then** the icon is not announced.
3. **Given** a dismissible alert, **When** a screen reader reaches its dismiss button, **Then** the button is announced as "Dismiss" and the ✕ glyph is not read.

### US-4 — A developer shows that something is loading — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-loading />`, **When** it renders, **Then** it is a `<span>` carrying `loading`, with `role="status"` and the translatable accessible name "Loading".
2. **Given** `dots size="lg"`, **When** it renders, **Then** it carries `loading-dots` and `loading-lg`, each of `spinner`, `dots`, `ring`, `ball`, `bars` and `infinity` maps to its daisyUI class, each size from `xs` to `xl` maps to its class, and two animations given together both apply.
3. **Given** no animation, **When** it renders, **Then** no animation class is emitted and daisyUI draws the spinner.
4. **Given** `label="Saving"`, **When** it renders, **Then** its accessible name is "Saving".
5. **Given** `class="text-primary"`, **When** it renders, **Then** `text-primary` is in its class list; the loading indicator takes no `variant`.
6. **Given** a loading indicator in a `<c-button>`'s slot, **When** it renders, **Then** it sits inside the button.
7. **Given** the loading indicator's gallery entry, **When** a developer opens it, **Then** every animation and size can be chosen and is shown, and the `mockup.browser` entry shows one inside a button.

### US-5 — A screen-reader user hears that something is loading — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a loading indicator with no `label`, **When** a screen reader reaches it, **Then** it hears a status named "Loading", in the page's language.
2. **Given** `label="Saving"`, **When** a screen reader reaches it, **Then** it hears "Saving" instead.

### US-6 — A developer adds a tooltip to a component — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-tooltip tip="Copy link">` wrapping a `<c-button>`, **When** it renders, **Then** a `<div>` carrying `tooltip` holds the button followed by a `tooltip-content` element with `role="tooltip"` and the text "Copy link", as a direct child, and nothing carries `data-tip`.
2. **Given** `placement="bottom end"`, **When** it renders, **Then** the wrapper carries `tooltip-bottom` and `tooltip-end`, every side (`top`, `bottom`, `left`, `right`) and alignment (`start`, `center`, `end`) maps to its daisyUI class, and a word daisyUI does not define adds nothing.
3. **Given** `variant="error"`, **When** it renders, **Then** the wrapper carries `tooltip-error`, each of daisyUI's seven tooltip colours maps to its class, and `neutral`, which daisyUI does not define for the tooltip, adds nothing.
4. **Given** `open`, **When** it renders, **Then** the wrapper carries `tooltip-open` and the hint shows without hover or focus.
5. **Given** a `content` slot, **When** it renders, **Then** the slot content fills the `tooltip-content` element in place of `tip`; **Given** a `content` slot holding only whitespace, **Then** `tip` is shown.
6. **Given** `id="copy-hint"`, **When** it renders, **Then** the `tooltip-content` element carries that id and the wrapper carries none, so a trigger written with `aria-describedby="copy-hint"` is described by the hint.
7. **Given** the tooltip's gallery entry, **When** a developer opens it, **Then** every side, alignment and colour and the open state can be chosen, rich content is shown, the trigger is an icon-only button with its own name, and the `mockup.browser` entry shows a trigger described by its tooltip through `aria-describedby`.

### US-7 — A keyboard user sees a tooltip's hint when its trigger takes focus — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a tooltip around a focusable trigger, **When** a keyboard user tabs to the trigger, or a pointer rests on it, **Then** the hint appears.
2. **Given** a tooltip around text that cannot take focus, **When** a keyboard user moves through the page, **Then** the hint does not appear; it shows on hover only.

### US-8 — A screen-reader user hears a tooltip's hint as the description of its trigger — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered tooltip, **When** a screen reader reads the page, **Then** the hint's text is in the page as an element with `role="tooltip"`, after its trigger, whether or not it is shown.
2. **Given** an icon-only button with `aria-label="Share"` and `aria-describedby` pointing at its tooltip's `id`, **When** a screen reader reaches it, **Then** the button is named "Share" and described by the hint.

### US-9 — A developer shows how far a task has got with a progress bar or a radial progress ring — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-progress value="40" label="Upload" variant="primary" />`, **When** it renders, **Then** it is a native `<progress>` carrying `progress` and `progress-primary`, with `value="40"`, `max="100"` and the accessible name "Upload".
2. **Given** `max="5" value="2"`, **When** it renders, **Then** it carries those values.
3. **Given** a progress bar with no `value`, or a `value` bound to `None`, **When** it renders, **Then** it has no `value` attribute, so the browser shows daisyUI's indeterminate animation; **Given** a `value` bound to `0`, **Then** it carries `value="0"`.
4. **Given** each of `neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning` and `error`, **When** the bar renders, **Then** it carries that colour's daisyUI class, and a colour daisyUI does not define adds nothing.
5. **Given** `<c-radial-progress value="70" label="Profile complete" />`, **When** it renders, **Then** it is a `<div>` carrying `radial-progress`, with `role="progressbar"`, a `style` beginning `--value:70;`, `aria-valuenow="70"`, `aria-valuemin="0"`, `aria-valuemax="100"`, the accessible name "Profile complete" and the visible text "70%"; a `value` bound to `0` is written and shown as "0%".
6. **Given** a radial progress with slot content, **When** it renders, **Then** the slot replaces the visible percentage and the value attributes are unchanged; **Given** a slot holding only whitespace, **Then** the percentage is shown.
7. **Given** `class="[--size:8rem] [--thickness:4px] text-primary"` and `style="color: red;"`, **When** the ring renders, **Then** the classes are in its class list and the caller's style follows `--value` in the `style` attribute.
8. **Given** a radial progress with no `value`, **When** it renders, **Then** it writes no `aria-valuenow` and no visible text.
9. **Given** the progress bar's gallery entry, **When** a developer opens it, **Then** every colour can be chosen and is shown, and the `mockup.phone` entry shows bars at several values and colours, one indeterminate, and rings at several values, one sized with `--size` and `--thickness`, one coloured and one with custom centre content.

### US-10 — A screen-reader user hears a progress bar's or a ring's name and value — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a progress bar with a `label` and a `value`, **When** a screen reader reaches it, **Then** it hears the label as the bar's name and its value against its maximum.
2. **Given** a progress bar with no `value`, **When** a screen reader reaches it, **Then** it hears that the progress is under way, with no value.
3. **Given** a radial progress with a `label` and a `value`, **When** a screen reader reaches it, **Then** it hears a progress bar with that name and value, from 0 to 100.

### US-11 — A developer pins alerts to an edge of the screen with a toast, such as the project's messages — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-toast>` holding two alerts, **When** it renders, **Then** it is a `<div>` carrying `toast`, holding both alerts in order, at daisyUI's default position (bottom end).
2. **Given** `placement="top center"`, **When** it renders, **Then** the wrapper carries `toast-top` and `toast-center`, each of `top`, `middle` and `bottom` and each of `start`, `center` and `end` maps to its daisyUI class, and a word daisyUI does not define adds nothing.
3. **Given** a toast, **When** it renders, **Then** it carries no `role` and no `aria-live` of its own, and each alert inside keeps its own role.
4. **Given** a toast with no content, **When** it renders, **Then** it is an empty wrapper.
5. **Given** the README's example, a `{% for message in messages %}` loop writing `<c-alert variant="{{ message.level_tag }}" dismissible>` inside `<c-toast placement="top end">`, **When** the page renders with an info, a success, a warning and an error message, **Then** each is a dismissible alert in its level's colour, in the order Django gave them.
6. **Given** a `debug` message, or one whose level tag a project added through `MESSAGE_TAGS`, **When** the same loop renders it, **Then** it is a plain alert with no colour class, and nothing raises.
7. **Given** the toast's gallery entry, **When** a developer opens it, **Then** every placement can be chosen, stacked alerts are shown (one with an icon, one with `role="status"`, one dismissible), and the description points to the README's messages example.

### US-12 — A screen-reader user hears each message in a toast once — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a toast holding an alert with `role="alert"` and one with `role="status"`, **When** the alerts appear, **Then** each is announced by its own role, and the toast adds no live region that would announce them a second time.

### US-13 — A developer holds the place of content still arriving with a skeleton — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-skeleton class="h-32 w-full" />`, **When** it renders, **Then** it is a `<div>` carrying `skeleton`, `h-32` and `w-full`, hidden from assistive technology.
2. **Given** `<c-skeleton text="Loading data…" />`, **When** it renders, **Then** it carries `skeleton` and `skeleton-text`, its content is "Loading data…", and it is not hidden from assistive technology.
3. **Given** `<c-skeleton text>Loading data…</c-skeleton>`, **When** it renders, **Then** the result is the same as in scenario 2.
4. **Given** a skeleton with no `text` and slot content, **When** it renders, **Then** the slot is its content and it stays hidden from assistive technology.
5. **Given** the skeleton's gallery entry, **When** a developer opens it, **Then** the description says how to size it and when it is read, and the `mockup.phone` entry shows a composed card placeholder: an image, an avatar and two lines of text.

### US-14 — A screen-reader user hears a text skeleton and nothing of a shape skeleton — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a page holding shape skeletons and a text skeleton reading "Loading data…", **When** a screen reader reads it, **Then** it hears "Loading data…" and nothing from the shapes.

## Behaviour

### Conventions

- All seven follow the conventions in FS-001: the attribute vocabulary, `class` merged into the root element's own class list, other attributes passed through to the root element, colour from the semantic palette, translatable text, composition through Cotton components, and every declared name given a default so nothing is read from the page's context.
- Particular here: `label` is the accessible name of the loading indicator, the progress bar and the radial progress; only the loading indicator has a default ("Loading"), because a progress bar's meaning depends on the task. The loading indicator, the radial progress and the skeleton take no `variant`, because daisyUI gives them no colour class: they are coloured with text or background utilities in `class`. `placement` takes two words on the tooltip and the toast. The tooltip sends `id` to its hint, not its root.
- The alert is the one feedback component that needs a script: `dismissible` and `delay` are Alpine.js attributes, and the host project loads Alpine. No feedback component renders a `<script>` element or an `on*=` attribute; Alpine's `x-*` attributes are neither.

### Alert

- `<c-alert>` renders `<div role="alert">` carrying `alert`. `variant` takes `info`, `success`, `warning` and `error`; `soft`, `outline` and `dash` give their `alert-*` classes and are not exclusive; `horizontal` and `vertical` each take a bare value or a breakpoint (`sm` to `2xl`), giving `alert-horizontal` or `sm:alert-horizontal`.
- A caller's `role` replaces `alert` (it is declared, so it is never written twice); `role="status"` asks for a polite announcement.
- Content is, in order: the icon (`<c-icon>`, `aria-hidden="true"`) when `icon` is given, then the slot, or the `title` paragraph and the slot together in one `<div>`, then the dismiss button. `variant` sets the colour only and never picks an icon. A project that wants an icon per level wraps `<c-alert>` in its own component.
- `dismissible` adds `x-data="{ show: true }" x-show="show" x-transition` to the alert and a `<c-button type="button" ghost size="xs" circle>` whose `x-on:click` sets `show` to false, named by the translatable "Dismiss", holding the ✕ glyph in an `aria-hidden` span. `delay`, on a dismissible alert only, adds an `x-init` timer of that many milliseconds; a value that is not a whole number adds none.
- Without Alpine.js the alert renders and reads, and the button does nothing. The README says so.

### Loading

- `<c-loading>` renders `<span class="loading" role="status" aria-label="…">`, named by `label` or the translatable "Loading". Each of `spinner`, `dots`, `ring`, `ball`, `bars` and `infinity` adds its `loading-*` class; daisyUI draws the spinner when none is given, and giving more than one emits every class named. `size` takes `xs` to `xl`.

### Tooltip

- `<c-tooltip>` renders a `<div class="tooltip">` holding the slot (the trigger) and then `<div class="tooltip-content" role="tooltip">` holding the `content` slot when it has more than whitespace, otherwise `tip`. It never writes `data-tip`, whose CSS-drawn text is not reliably exposed to assistive technology. daisyUI shows the hint on hover, on `tooltip-open`, and while anything inside the wrapper has keyboard focus, and hides it with opacity, so the text stays in the accessibility tree.
- `placement` takes one side and one alignment, each word giving its `tooltip-*` class. `variant` takes daisyUI's seven tooltip colours (`primary`, `secondary`, `accent`, `info`, `success`, `warning`, `error`). `open` gives `tooltip-open`.
- `id` goes on the `tooltip-content` element. The component cannot write `aria-describedby` on a trigger it receives in its slot, so the trigger carries it, and the description shows how.
- A tooltip is a description, not a name: an icon-only trigger still needs its own `aria-label`. Wrapping text that cannot take focus gives a hint on hover only. Escape does not dismiss the hint while its trigger keeps focus; that takes a script the project supplies.

### Progress and radial progress

- `<c-progress>` renders a native `<progress class="progress">` with `max` (default 100), `value` when it is neither empty nor `None` (so a bound `0` is kept), `variant` taking daisyUI's eight progress colours, and `aria-label` from `label`. A value above `max` is rendered as given; the browser limits the bar.
- `<c-radial-progress>` renders `<div class="radial-progress" role="progressbar">` with `style="--value:<value>;"` followed by the caller's `style`, `aria-valuemin="0"`, `aria-valuemax="100"`, and `aria-valuenow` and the visible `<value>%` only when `value` is given. `value` is required and declared with an empty default. Slot content with more than whitespace replaces the visible percentage. Size and thickness are daisyUI's `--size` and `--thickness` CSS variables, set with classes such as `[--size:8rem]`; there is no `size`.
- `value` on both must be a number (0 to `max`, or 0 to 100), never unvalidated user input: autoescaping keeps it inside the attribute but not inside the `--value` declaration. Both descriptions say so.

### Toast

- `<c-toast>` renders `<div class="toast">` around the slot, with no `role` or `aria-live`: the alerts inside are live regions already. `placement` takes one vertical (`top`, `middle`, `bottom`) and one horizontal (`start`, `center`, `end`) word, each giving its `toast-*` class; with none, daisyUI places it at the bottom end.
- daisyUI fixes the toast to the viewport. Two toasts with the same placement overlap; placing them is the project's job. Messages present when the page first loads are not announced by any live region, a limit of the platform.
- Django's messages framework is wired up by the project. The README's example loops over `messages` and writes one `<c-alert variant="{{ message.level_tag }}" dismissible>` per message inside a `<c-toast>`. Django's `info`, `success`, `warning` and `error` tags are alert colours; `debug` and any tag a project adds through `MESSAGE_TAGS` give the plain alert. The alert knows nothing of message levels.

### Skeleton

- `<c-skeleton>` renders `<div class="skeleton">`, sized with utility classes in `class`. Without `text` it carries `aria-hidden="true"`, since an empty shape says nothing, and the slot is its content. `text` adds `skeleton-text` and keeps it readable: given a string it is the content, given bare it leaves the slot as the content.

### Documentation and gallery

- Each of the seven is annotated for the component gallery (FS-009). The gallery previews a component with its declared defaults, so examples that need several instances or markup beside the component are composed in other entries: the toast's slot example holds an alert with an icon, a polite alert and a dismissible alert; the `mockup.browser` entry holds a loading indicator inside a button and a tooltip linked to its trigger; the `mockup.phone` entry (FS-008) holds progress bars, radial progress rings and a skeleton card placeholder. Each component's description names the entry that holds its examples.
- The progress bar's and the radial progress's own previews have no value and no name until the viewer types them, and their descriptions say what to type (`value="40" label="Upload progress"` for the bar, `value="70" label="Upload progress"` for the ring).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **The alert keeps its Alpine.js dismiss button and `delay`**, drawn by `<c-button>`, named "Dismiss" with its glyph hidden. The package ships no script; the project loads Alpine, and the demo loads it so the dismiss button works in the gallery.
- **The alert keeps daisyUI's `role="alert"`**, and a caller's `role` replaces it, so `role="status"` gives a polite announcement.
- **`variant` sets an alert's colour and never picks an icon**; `icon` draws one (https://github.com/django-mvp/daisy-cotton/issues/136).
- **The loading indicator's six animations are booleans** named as daisyUI names them.
- **No `variant` on the loading indicator, the radial progress or the skeleton**, since daisyUI gives them no colour class.
- **The radial progress is sized through `--size` and `--thickness` in `class`**, not a `size` attribute, which belongs to the `xs`–`xl` scale.
- **`label` is the accessible name** of the loading indicator, the progress bar and the radial progress, as it is on the swap.
- **The skeleton's `text` is both the modifier and, given a string, the content.** A shape is hidden from assistive technology; a text skeleton is read.
- **The toast has no live region**, so a message is not announced twice.
- **The tooltip always renders its hint as a `tooltip-content` element with `role="tooltip"`, never `data-tip`, after its trigger**, and takes `id` on that element.
- **`placement` is one value of two words** on the tooltip and the toast, as on the dropdown.
- **Examples that need several instances live in the toast's, `mockup.browser`'s and `mockup.phone`'s entries.**

## Out of scope

- Any script beyond the alert's Alpine.js attributes: dismissing a tooltip with Escape, and stacking, queueing or timing toasts, are the project's. The toast is daisyUI's positioning wrapper and nothing more.
- Wiring the alert or the toast to Django's messages framework: the project loops over its messages, as the README shows. The alert takes plain values.
- `<c-button>`, which draws the alert's dismiss button: FS-002. The icon it draws, and the conventions every component follows: FS-001.
- The status indicator (`<c-status>`) and the countdown: FS-005. The steps that show progress through a process: FS-003.
- The `mockup.browser` and `mockup.phone` frames that hold the composed examples: FS-008.
- The gallery, its annotations, its linter and the demo that loads Alpine.js: FS-009.

## Code

- `daisy_cotton/templates/cotton/alert.html` (`<c-alert>`)
- `daisy_cotton/templates/cotton/loading.html` (`<c-loading>`)
- `daisy_cotton/templates/cotton/progress.html` (`<c-progress>`)
- `daisy_cotton/templates/cotton/radial_progress.html` (`<c-radial-progress>`)
- `daisy_cotton/templates/cotton/skeleton.html` (`<c-skeleton>`)
- `daisy_cotton/templates/cotton/toast.html` (`<c-toast>`)
- `daisy_cotton/templates/cotton/tooltip.html` (`<c-tooltip>`)
- `daisy_cotton/templates/cotton/mockup/browser.html`, `daisy_cotton/templates/cotton/mockup/phone.html` (the composed gallery examples; FS-008)
- `daisy_cotton/templatetags/daisy_cotton.py` (`variation`, `responsive`; FS-001)
- Tests: `tests/test_alert.py`, `tests/test_loading.py`, `tests/test_progress.py`, `tests/test_radial_progress.py`, `tests/test_skeleton.py`, `tests/test_toast.py`, `tests/test_tooltip.py`, `tests/test_feedback_no_script.py`, and `tests/test_demo.py` (`TestPreviewAssetsScopedToRawPage::test_raw_page_loads_alpines_browser_build`, the demo's Alpine.js; FS-009)
- Docs: `README.md` (the alert and its Alpine.js requirement, and the toast with Django's messages framework), `CHANGELOG.md` (v0.1.0, v0.2.0, v0.4.0), `docs/ROADMAP.md` (R6)
