# FS-002: Buttons and actions

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer gets daisyUI's five action components as Cotton components: `<c-button>`, `<c-modal>`, `<c-dropdown>`, `<c-swap>` and `<c-fab>`. Each emits the markup and classes daisyUI documents and takes daisyUI's own names for its modifiers. The button is the one the others are built on: the dropdown and the FAB draw their triggers with it, and the modal draws its close button with it. None of them ships a script. The dropdown opens through the browser's popover support, the swap and the FAB through a checkbox and focus, and the modal through the dialog element, which the host project opens with one call from its own trigger. The person using the page gets buttons that announce their name and state, a dialog that is named and closes on Escape, a dropdown that opens and closes from the keyboard and reports whether it is open, a swap that is a named checkbox, and a FAB whose actions can each be reached with Tab. daisyUI's theme controller gets no component: it is a class on a checkbox, so a theme toggle is a swap with that class on its checkbox.

## User stories

### US-1 — A developer builds a button, or a link styled as one — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-button variant="primary" size="xl" soft>Save</c-button>`, **When** it renders, **Then** it is a `<button>` carrying `btn`, `btn-primary`, `btn-xl` and `btn-soft`, with "Save" as its content.
2. **Given** each of the eight colours, the five sizes from `xs` to `xl`, and each of the booleans `outline`, `dash`, `soft`, `ghost`, `link`, `active`, `wide`, `block`, `square` and `circle`, **When** the button renders, **Then** each gives its daisyUI class, and two style booleans given together (`outline` and `ghost`) both apply.
3. **Given** `<c-button href="/next" text="Next">`, **When** it renders, **Then** it is an `<a>` with that `href` and the `btn` class, and "Next" sits in a `<span>`.
4. **Given** `<c-button disabled>`, **When** it renders, **Then** it is a `<button>` with the native `disabled` attribute.
5. **Given** `icon="bi bi-plus"`, text and slot content, **When** it renders, **Then** the icon comes first, drawn by `<c-icon>`, then the text, then the slot.
6. **Given** `<c-button class="mt-4" data-test="x">`, **When** it renders, **Then** `mt-4` is in the element's own class list, never on its icon, and `data-test="x"` is on the element.
7. **Given** a `variant` or `size` daisyUI does not define, or the old `full`, **When** it renders, **Then** no class is emitted for it and nothing raises.
8. **Given** the button's gallery entry, **When** a developer opens it, **Then** every colour, size, style, behaviour and modifier can be chosen and is shown rendered.

### US-2 — A screen-reader user hears an icon-only button by its name, and a disabled link button as disabled — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-button icon="…" circle aria-label="Add">`, **When** a screen reader reaches it, **Then** the icon is hidden from it and the button is announced as "Add".
2. **Given** `<c-button href="/next" disabled>`, **When** it renders, **Then** the link carries `btn-disabled`, `aria-disabled="true"`, `role="button"` and `tabindex="-1"`, so it is announced as a disabled button and Tab skips it.

### US-3 — A developer builds a modal dialog — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-modal id="confirm" title="Delete item?">…</c-modal>`, **When** it renders, **Then** it is a `<dialog>` with id `confirm` and the `modal` class, its `modal-box` holds the body, and the heading "Delete item?" names the dialog through `aria-labelledby`.
2. **Given** a modal with an `actions` slot, **When** it renders, **Then** the actions appear in daisyUI's `modal-action` row at the foot of the box, and with no `actions` there is no row.
3. **Given** `placement="bottom"`, **When** it renders, **Then** the dialog carries `modal-bottom`, and each of `top`, `middle`, `bottom`, `start` and `end` maps to its daisyUI class.
4. **Given** `closable`, **When** it renders, **Then** the box holds a `<c-button type="button">` whose accessible name is the translatable "Close" and whose `onclick` calls the dialog's `close()`.
5. **Given** `open`, **When** the page loads, **Then** the dialog is already shown, so a server can render it again after a failed form submission.
6. **Given** `class` and `content_class`, **When** it renders, **Then** `class` lands on the dialog and never on the close button, and `content_class` on the box.
7. **Given** no `id`, **When** it renders, **Then** the dialog carries no `id` attribute, and a `title` with no `id` writes no `aria-labelledby`.
8. **Given** the modal's gallery entry, **When** a developer opens it, **Then** it shows how a trigger opens the dialog with `showModal()`, and with `id` set and `open` on, each placement, the close button and the actions row rendered.

### US-4 — A user closes a modal with Escape, its close button or its backdrop — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a modal opened with `showModal()`, **When** a keyboard user presses Escape, **Then** it closes and focus returns to the element that opened it.
2. **Given** an open modal, **When** the user clicks the backdrop or the close button, **Then** it closes.
3. **Given** a modal inside a form, **When** the user activates the close button or the backdrop, **Then** the dialog closes and the form is not submitted.

### US-5 — A developer builds a dropdown — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-dropdown text="Options" variant="primary">…</c-dropdown>`, **When** it renders, **Then** `<c-button type="button">` draws the trigger with that text and colour, and the trigger's `popovertarget` names the panel holding the slot content.
2. **Given** two dropdowns on one page with no `id` given, **When** they render, **Then** each panel has its own id and each trigger targets its own panel; **Given** `id="account"`, **Then** the panel's id is `account`.
3. **Given** `placement="top end"`, **When** it renders, **Then** the panel carries `dropdown`, `dropdown-top` and `dropdown-end`, every side (`top`, `bottom`, `left`, `right`) and alignment (`start`, `center`, `end`) maps to its daisyUI class, and a word daisyUI does not define adds nothing.
4. **Given** a `style` on the dropdown, **When** it renders, **Then** the trigger keeps its `anchor-name` and the panel its `position-anchor`, so the panel still sits against its trigger.
5. **Given** `class` and `content_class`, **When** it renders, **Then** `class` lands on the wrapper and never on the default trigger, and `content_class` on the panel.
6. **Given** a `button` slot, **When** it renders, **Then** the slot content replaces the default trigger, the dropdown's extra attributes land on the wrapper instead, and the documentation states that the custom trigger must carry `popovertarget` set to the dropdown's `id`, `type="button"` and `style="anchor-name: --<id>"`.
7. **Given** the dropdown's gallery entry, **When** a developer opens it, **Then** every placement can be chosen and a menu panel is shown.

### US-6 — A user opens and closes a dropdown from the keyboard or the pointer, and hears whether it is open — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered dropdown, **When** a keyboard user focuses the trigger and presses Enter or Space, **Then** the panel opens and the trigger is announced as expanded.
2. **Given** an open dropdown, **When** the keyboard user presses Escape, **Then** it closes and focus is back on the trigger.
3. **Given** an open dropdown, **When** the user clicks outside it, **Then** it closes.
4. **Given** a dropdown inside an open modal, **When** it opens, **Then** its panel shows above the modal's content.

### US-7 — A developer builds a swap — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-swap label="Dark mode">` with `on` and `off` slots, **When** it renders, **Then** it is a `<label>` carrying `swap`, holding a checkbox named "Dark mode" and the two slots in `swap-on` and `swap-off`.
2. **Given** `rotate`, `flip` or `active`, **When** it renders, **Then** the wrapper carries `swap-rotate`, `swap-flip` or `swap-active`, and none of them without being given.
3. **Given** an `indeterminate` slot, **When** it renders, **Then** that content sits in `swap-indeterminate`, and with none there is no such element.
4. **Given** `checked disabled name="theme" value="dark"`, **When** it renders, **Then** those land on the checkbox and never on the wrapper, and any attribute the swap does not declare lands on the wrapper.
5. **Given** `input_class="theme-controller" value="dark"`, **When** it renders, **Then** the checkbox carries `theme-controller` and is daisyUI's theme toggle.
6. **Given** the swap's gallery entry, **When** a developer opens it, **Then** the plain, rotate and flip styles and the checked and active states can be chosen and are shown.

### US-8 — A keyboard user toggles a swap and hears its name and state — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a swap with a `label`, **When** a keyboard user tabs to it, **Then** the checkbox takes focus with a visible focus indicator and is announced as a checkbox with that name and its checked state.
2. **Given** focus on the swap, **When** the keyboard user presses Space, **Then** the checkbox toggles and the content flips.

### US-9 — A developer builds a floating action button — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-fab icon="…" aria-label="Actions">` with three `<c-button>` actions in its slot, **When** it renders, **Then** it is a `<div>` carrying `fab`, whose first child is a large circular `<c-button type="button" tabindex="0">` with that icon and name, followed by the three actions.
2. **Given** `size` or `variant` on the FAB, **When** it renders, **Then** they reach the trigger and replace its defaults, and no trigger attribute reaches the wrapper.
3. **Given** a FAB with no actions, **When** it renders, **Then** it is the trigger alone, daisyUI's one-button form.
4. **Given** `flower`, **When** it renders, **Then** the wrapper carries `fab-flower`.
5. **Given** a `close` or a `main_action` slot, **When** it renders, **Then** the content sits in `fab-close` or `fab-main-action`, after the trigger and before the actions, and takes the trigger's place while the FAB is open.
6. **Given** a `button` slot, **When** it renders, **Then** it replaces the default trigger and the FAB's extra attributes land on the wrapper instead.
7. **Given** `class`, **When** it renders, **Then** it lands on the wrapper and never on the default trigger.
8. **Given** the FAB's gallery entry, **When** a developer opens it, **Then** the column and flower arrangements are shown, with an accessible name on every icon-only action and one labelled action.

### US-10 — A keyboard user opens a FAB and reaches each of its actions — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a rendered FAB, **When** a keyboard user tabs to the trigger, **Then** the actions appear, and each can be reached with Tab and activated.
2. **Given** a rendered FAB, **When** a pointer user clicks the trigger, in any browser, **Then** the FAB opens, because the trigger is explicitly focusable.

## Behaviour

### Conventions

- All five follow the conventions in FS-001: the attribute vocabulary, `class` merged into the root element's own class list, other attributes passed through to the root element, colour from the semantic palette, translatable text, no script of their own, composition through Cotton components, and every declared name given a default so nothing is read from the page's context.
- Particular here: `placement` is the name for both the dropdown's and the modal's placement classes; an inner surface takes extra classes through `content_class` (the dropdown's panel, the modal's box) or `input_class` (the swap's checkbox); and the dropdown and the FAB send their extra attributes to the trigger they draw, not to their root element, unless a `button` slot replaces that trigger.

### Button

- `<c-button>` renders an `<a href>` when `href` is given and a `<button>` otherwise. It takes `variant` (`neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning`, `error`), `size` (`xs`–`xl`), the style booleans `outline`, `dash`, `soft`, `ghost` and `link`, the behaviour booleans `active` and `disabled`, and the modifier booleans `wide`, `block`, `square` and `circle`, each giving its `btn-*` class. Two style booleans given together both apply; the component does not choose between them.
- Content is `icon` (drawn by `<c-icon>` with `aria-hidden="true"`), then `text` in a `<span>`, then the default slot. An icon after the text goes in the slot. A button holding only an icon has no accessible name unless the caller gives `aria-label`.
- `disabled` on a `<button>` is the native attribute. On a link, which cannot carry it, it is `btn-disabled`, `aria-disabled="true"`, `role="button"` and `tabindex="-1"`.
- The button is laid out to emit no whitespace around itself, so it can sit inside a sentence.

### Modal

- `<c-modal>` renders a `<dialog class="modal">` holding a `modal-box` with, in order, the close button when `closable`, the `title` heading (`<h2>`), the default slot and the `actions` row (`modal-action`), then a `modal-backdrop`. `id` is required for a trigger to reach it; it is written only when given.
- `title` names the dialog through `aria-labelledby="<id>-title"` when `id` is set. With neither `title` nor `aria-label` the dialog is unnamed, and the description asks for one.
- `placement` gives `modal-top`, `modal-middle`, `modal-bottom`, `modal-start` or `modal-end`. Width comes from classes on the box, through `content_class`; there is no `size`.
- The close button and the backdrop are `type="button"` buttons whose inline `onclick` calls the dialog's `close()`, and the dialog holds no form, so they close the dialog inside a form around the modal too. These two handlers are the only script any action component writes. Escape is the browser's own.
- The host project opens the modal from its own trigger by calling `showModal()` on the dialog. `open` renders `<dialog open>`: shown, but not modal, so Escape does not close it and focus is not trapped, though the backdrop and the close button still do. A project that needs a dialog shown as modal on load calls `showModal()` itself.

### Dropdown

- `<c-dropdown>` uses daisyUI's popover method: a wrapper `<div>` holding the trigger and a `<div popover>` panel carrying `dropdown`, its placement classes, `bg-base-100 rounded-box min-w-52 shadow-sm` and `content_class`, holding the default slot. The browser opens it by click, Enter and Space, closes it on Escape and on a click outside, returns focus to the trigger, and reports the trigger as expanded or collapsed, with no script.
- The default trigger is `<c-button type="button">` given the dropdown's extra attributes, so `text`, `icon`, `variant` and the rest of the button's vocabulary reach it. `type="button"` keeps it from submitting a form around it. Its `popovertarget` and `style="anchor-name: --<id>"` are written after the caller's attributes, so a caller's `style` cannot remove the anchor.
- The panel's id is `id` when given, otherwise one the `unique_id` tag (FS-001) makes for this render, so two dropdowns never share a panel.
- `placement` takes one side (`top`, `bottom`, `left`, `right`) and one alignment (`start`, `center`, `end`) in one value, such as `"top end"`; each word gives its `dropdown-*` class. Placement relies on CSS anchor positioning: in a browser without it the panel still opens and closes but may not sit beside its trigger.
- A `button` slot replaces the default trigger. The dropdown's extra attributes then land on the wrapper, and the custom trigger must carry `popovertarget` set to the dropdown's `id`, `type="button"` and `style="anchor-name: --<id>"`, so a dropdown with a custom trigger needs an `id`.
- The panel opens in the browser's top layer, so it shows above an open modal.

### Swap

- `<c-swap>` renders a `<label class="swap">` holding an `<input type="checkbox">`, the `on` slot in `swap-on`, the `off` slot in `swap-off` and, when given, the `indeterminate` slot in `swap-indeterminate`. daisyUI removes the checkbox's appearance and stacks it under the two faces, so it stays a Tab stop with the browser's own focus ring.
- `rotate`, `flip` and `active` give `swap-rotate`, `swap-flip` and `swap-active` on the wrapper; `active` is there for a project's own script to toggle.
- `label` names the checkbox through `aria-label`; both faces stay in the accessibility tree, so their text cannot name it reliably. `checked`, `disabled`, `name`, `value` and `input_class` land on the checkbox; every other attribute lands on the wrapper.
- The indeterminate state can only be set by script. The slot renders, and the project supplies the script.
- A theme toggle is `<c-swap input_class="theme-controller" value="dark">` with a sun and a moon in its slots.

### FAB

- `<c-fab>` renders a `<div class="fab">` whose children are, in order, the trigger, the `close` slot in `fab-close`, the `main_action` slot in `fab-main-action`, and the default slot as the actions. daisyUI styles the trigger only as the first child carrying `tabindex`, and shows the other children while focus is inside the FAB.
- The default trigger is `<c-button type="button" size="lg" circle tabindex="0">` given the FAB's extra attributes, so a caller's `size` or `variant` replaces the defaults. `tabindex="0"` makes browsers that do not focus a clicked button focus this one, so a click opens the FAB everywhere.
- `flower` gives `fab-flower`, which arranges the actions in a quarter circle; daisyUI shows at most four actions that way.
- A `button` slot replaces the default trigger; it must be focusable and carry `tabindex`. The FAB's extra attributes then land on the wrapper.
- An icon-only trigger or action has no name unless the caller gives one. Placing two FABs on one page is the project's job.

### Documentation and gallery

- Each of the five is annotated for the component gallery (FS-009). The modal's `@trigger` shows the markup that opens it. The dropdown's and FAB's triggers are drawn from attributes the gallery cannot prefill, so their descriptions say what to type (`text="Options"`, `icon="bi bi-plus-lg" aria-label="Actions"`); the swap's `label` is the same.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **The dropdown uses the popover method**, the only one of daisyUI's three that reports its open state and closes on Escape and outside a click with no script, while its trigger stays a real button drawn by `<c-button>`. Hover-to-open, `dropdown-open` and `dropdown-close` go with the other methods.
- **`placement`** is daisyUI's own name for the dropdown's and the modal's placement classes; it replaced `valign`, `halign` and `position`.
- **The modal is daisyUI's plain box with an actions row, not a card.** `title` stays because it names the dialog; `size`, `icon`, `footer` and `footer_end` went. A card inside a modal is a `<c-card>` in the slot.
- **The modal closes from `type="button"` buttons calling `close()`, never a `method="dialog"` form**, so it works inside a form (https://github.com/django-mvp/daisy-cotton/issues/158).
- **`class` goes to the root element; an inner surface takes `content_class`**, the name the dropdown already used.
- **The button keeps only daisyUI's modifiers plus `text`, `icon` and `href`.** `full` became `block`; `align`, `reverse` and `condition` went.
- **The swap's checkbox takes the control's state, form attributes and name**; everything else goes to the wrapper.
- **The theme controller has no component**: it is a class on a checkbox, and the swap carries it.
- **The FAB's trigger is a `<c-button>` with `tabindex="0"`**, so a click opens the FAB in every browser.
- **A panel as wide as its trigger, or one that moves to the side with room, is left to `content_class`**, since daisyUI offers neither (https://github.com/django-mvp/daisy-cotton/issues/137, https://github.com/django-mvp/daisy-cotton/issues/138).

## Out of scope

- The theme controller: excluded. daisyUI defines it as a class added to a checkbox, radio or toggle, a modifier of other components; a swap with `input_class="theme-controller"` is the theme toggle.
- Any script: the modal's trigger, a swap's indeterminate state and any dropdown positioning beyond CSS anchor positioning are the project's. The modal's two close handlers are the one exception.
- daisyUI's other dropdown methods (`<details>` and CSS focus) and the classes that belong only to them (`dropdown-content`, `dropdown-hover`, `dropdown-open`, `dropdown-close`), and the modal's legacy `modal-toggle` checkbox method: excluded, because they cannot report their state or close on Escape without script.
- The icon a button draws, and the conventions every component follows: FS-001.
- A menu inside a dropdown panel: FS-003. A card inside a modal: FS-005. A tooltip on a FAB action: FS-006. A checkbox or toggle outside a swap: FS-007.
- The gallery, its annotations and its linter: FS-009.

## Code

- `daisy_cotton/templates/cotton/button.html` (`<c-button>`)
- `daisy_cotton/templates/cotton/modal/index.html` (`<c-modal>`)
- `daisy_cotton/templates/cotton/dropdown/index.html` (`<c-dropdown>`)
- `daisy_cotton/templates/cotton/swap.html` (`<c-swap>`)
- `daisy_cotton/templates/cotton/fab.html` (`<c-fab>`)
- `daisy_cotton/templatetags/daisy_cotton.py` (`unique_id`, `variation`; FS-001)
- Tests: `tests/test_button.py`, `tests/test_modal.py`, `tests/test_dropdown.py`, `tests/test_swap.py`, `tests/test_fab.py`, and `tests/test_render_all.py` (`TestActionComponentsShipNoScript`)
- Docs: `README.md` (*Scope & philosophy*, "Not a JavaScript layer", on the modal's close handlers), `CHANGELOG.md` (v0.1.0, v0.2.0, v0.3.1), `docs/ROADMAP.md` (R4)
