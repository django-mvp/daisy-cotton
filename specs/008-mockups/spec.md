# FS-008: Mockups

**Serves**: G1 (Every daisyUI component that is neither built from other daisyUI components nor a modifier class for another component has a Cotton component here), G2 (Every component is documented and presented in an interactive component gallery, well enough to use without reading its template), G3 (Every component emits accessible markup by default)

A developer frames content in one of daisyUI's mockups, usually on a documentation or marketing page: a screenshot or a page inside a browser window with an address bar (`<c-mockup.browser>`), an application inside an operating-system window (`<c-mockup.window>`), a mobile screen inside a phone (`<c-mockup.phone>`), or a terminal session inside a code block (`<c-mockup.code>`, one `<c-mockup.code.line>` per line). Each frame emits daisyUI's markup, takes its colours from the semantic palette so it follows the active theme, and lays nothing out on the content it frames: the content sizes and places itself. The person using the page reads the framed content and the browser's address, and is not told about the frame's decoration; a keyboard user can reach a code block wider than the page and scroll it.

## User stories

### US-1 — A developer frames content in a browser, window or phone mockup — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `mockup.browser`, `mockup.window` or `mockup.phone` with content, `class` and another attribute, **When** it renders, **Then** the class is merged into the root's class list, the attribute reaches the root, and the content renders.
2. **Given** `<c-mockup.browser url="https://example.com">` with content, **When** it renders, **Then** the URL shows in the address bar of `mockup-browser-toolbar`, and the content sits in a plain `<div>` after the toolbar.
3. **Given** `mockup.window` with content, **When** it renders, **Then** the content sits in one plain `<div>`, with no fixed height or centring imposed on it.
4. **Given** `mockup.phone` with content, **When** it renders, **Then** the content sits in `mockup-phone-display`, coloured from the semantic palette (`bg-base-100 text-base-content`) and never a literal Tailwind colour.
5. **Given** a page whose context holds a variable named `url`, **When** a `mockup.browser` with no `url` renders, **Then** the address bar stays empty.
6. **Given** each mockup's gallery entry, **When** a developer opens it, **Then** it shows the frame holding an example of this package's components.

### US-2 — A developer shows a terminal session in a code mockup — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `<c-mockup.code>` holding `<c-mockup.code.line prefix="$" text="pip install daisy-cotton" />` and `<c-mockup.code.line text="Successfully installed daisy-cotton" />`, **When** it renders, **Then** it is a `mockup-code` block of two `<pre>` lines, the first showing `$` before its text and the second no prefix.
2. **Given** `mockup.code.line` with no `prefix`, or with `prefix=""`, **When** it renders, **Then** the line carries no `data-prefix` attribute; **Given** `prefix="#"`, **Then** it carries `data-prefix="#"`.
3. **Given** `mockup.code` or `mockup.code.line` with `class` and another attribute, **When** it renders, **Then** the class is merged into its root's class list and the attribute reaches the root.
4. **Given** a page whose context holds a variable named `prefix`, **When** a line with no `prefix` renders, **Then** it carries no prefix.

### US-3 — A keyboard user scrolls a code mockup wider than the page — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** a `mockup.code` whose lines are wider than the box, **When** a keyboard user tabs to it, **Then** it takes focus with a visible focus indicator and scrolls with the arrow keys.
2. **Given** `tabindex="-1"` on `mockup.code`, **When** it renders, **Then** the block carries that one `tabindex` and no second one.

### US-4 — A screen-reader user reads a mockup's content and address, and not its decoration — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/daisy-cotton/pull/201

**Acceptance scenarios**

1. **Given** `mockup.phone`, **When** a screen reader reads it, **Then** the camera is hidden from it and the screen's content is read.
2. **Given** `mockup.browser` with `url`, **When** a screen reader reads it, **Then** the URL can be read, and neither it nor its toolbar is hidden.
3. **Given** `mockup.window` or `mockup.browser`, **When** a screen reader reads it, **Then** the frame's dots are not announced, because daisyUI draws them in CSS.

## Behaviour

### Conventions

- Every mockup follows the conventions in FS-001: `class` merged into the root's class list, other attributes passed through to the root, colour from the semantic palette, no script. They take no `variant`, `size` or other modifier, since daisyUI defines none for them.

### Frames

- `mockup.browser` renders `<div class="mockup-browser border border-base-300 bg-base-100 w-full">` holding a `mockup-browser-toolbar` with the `url` in an `input`-styled `<div>`, then the slot in a plain `<div>`.
- `mockup.window` renders `<div class="mockup-window border border-base-300 bg-base-100">` holding the slot in a plain `<div>`. daisyUI draws the window's dots in CSS.
- `mockup.phone` renders `<div class="mockup-phone">` holding a `mockup-phone-camera` with `aria-hidden="true"` and a `mockup-phone-display` carrying `bg-base-100 text-base-content` around the slot.
- No frame imposes a height, a centring or a literal colour on its content. A project that wants the content centred wraps it, for example in `<div class="grid place-content-center">`.

### Code

- `mockup.code` renders `<div class="mockup-code w-full" tabindex="0">` around its slot. `tabindex` is declared with a default of `0`, so the block is a Tab stop and a caller's own value replaces it once.
- `mockup.code.line` renders `<pre>` with `data-prefix` only when `prefix` is given and not empty, holding `<code>` with `text` then the slot. daisyUI draws the prefix from `data-prefix`. A line has no prefix by default: a shell prompt is `prefix="$"`, and an output line gives none.

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md). Research: [research.md](research.md).

- **A code line has no default prefix**, as in daisyUI's markup, so an output line needs no override and a `>` or a line number is as easy as `$`.
- **The frames impose no layout and no literal colour** on their content. The phone's display takes the base colours `mockup.browser` and `mockup.window` already used, so it follows the active theme.
- **The code block is a Tab stop by default**, so a block that overflows can be scrolled from the keyboard.
- **Each frame keeps daisyUI's content wrapper `<div>`.**

## Out of scope

- The components shown inside a mockup: each belongs to its own spec, FS-002 to FS-007.
- Highlighting code, numbering lines, or copying a code block to the clipboard: excluded. daisyUI's code mockup does none of them, and the last needs script.
- The conventions every component follows: FS-001.
- The gallery, its annotations and its linter: FS-009.

## Code

- `daisy_cotton/templates/cotton/mockup/browser.html` (`<c-mockup.browser>`)
- `daisy_cotton/templates/cotton/mockup/window.html` (`<c-mockup.window>`)
- `daisy_cotton/templates/cotton/mockup/phone.html` (`<c-mockup.phone>`)
- `daisy_cotton/templates/cotton/mockup/code/index.html` (`<c-mockup.code>`)
- `daisy_cotton/templates/cotton/mockup/code/line.html` (`<c-mockup.code.line>`)
- Tests: `tests/test_mockup.py`, `tests/test_mockup_code.py`, and `tests/test_semantic_palette.py` (literal colours, FS-001)
- Docs: `README.md` (the component list), `CHANGELOG.md` (v0.1.0, Changed), `docs/ROADMAP.md` (R8)
