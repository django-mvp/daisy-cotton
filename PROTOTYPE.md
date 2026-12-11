# Prototype: new props on alert, hero, navbar and dropdown

Reference branch only. It is never merged; the changes are rebuilt on `main` test-first.

## What it covers

| Issue | Component | Change |
|---|---|---|
| https://github.com/django-mvp/daisy-cotton/issues/181 | `alert` | `title` prop: semibold title over the message, icon aligned to the top (`items-start`). No title, no change. |
| https://github.com/django-mvp/daisy-cotton/issues/141 | `hero` | `overlay_class`: classes on the overlay, such as `bg-neutral/30`. Giving it draws the overlay. |
| https://github.com/django-mvp/daisy-cotton/issues/139 | `navbar` | `start_class`, `center_class`, `end_class`: classes on the three sections. |
| (Sam, 2026-12-11) | `navbar` | Default slot removed: content goes in `start`, `center` or `end`. The rebuild updates FR-014 and its scenario in `specs/003-navigation-components/spec.md`. No caller in django-mvp's repositories uses the default slot. |
| https://github.com/django-mvp/daisy-cotton/issues/140 | `navbar` | `tag`: `nav` (default), `header` or `div`. The default "Main" name is written only on `nav`; an explicit `aria-label` is always written. |
| https://github.com/django-mvp/daisy-cotton/issues/137 | `dropdown` | `match_width`: panel `width` and `min-width` set to `anchor-size(width)`. Browsers without anchor positioning keep `min-w-52`. |
| https://github.com/django-mvp/daisy-cotton/issues/138 | `dropdown` | Panel style gains `position-try-fallbacks: flip-block, flip-inline, flip-block flip-inline`. |

All six are resolve work: each adds one prop to a component an existing spec already describes. They make one pull request.

## Decisions

- 2026-12-11, Sam: remove the navbar's default slot. Anything in it sat outside the three sections and broke the bar's alignment.

- Alert title is a `<p class="font-semibold">`, not a heading. The component cannot know the page's heading level, and a heading inside every titled alert would clutter the outline.
- `overlay_class` implies `overlay`. A caller who styles the overlay wants it drawn.
- `tag` writes the element given. The rebuild should accept only `nav`, `header` and `div`.
- The flip list adds the combined `flip-block flip-inline` to the two the issue proposed. With `bottom end` near the bottom-left corner, neither single flip fits and the panel otherwise covers its trigger.

## The look

| File | Lands on `main` at |
|---|---|
| `daisy_cotton/templates/cotton/alert.html` | same path |
| `daisy_cotton/templates/cotton/hero.html` | same path |
| `daisy_cotton/templates/cotton/navbar.html` | same path |
| `daisy_cotton/templates/cotton/dropdown/index.html` | same path |

Screens, on the gallery at port 8023, at 390 px and 1280 px:

- `/django-cotton-gallery/alert/?title=Trial+ending&variant=info`
- `/django-cotton-gallery/hero/?overlay_class=bg-neutral/30`
- `/django-cotton-gallery/navbar/?tag=header&start_class=w-auto+grow+min-w-0&end_class=w-auto+shrink-0`
- `/django-cotton-gallery/dropdown/index/?match_width=True`

## Faked or skipped

- No tests, no changelog, no README or docs changes.
- New classes are written out in full in the templates, so a project's own Tailwind scan finds them. The rebuild keeps them that way.
- `tag` is not validated.

## What it replaces

Nothing.
