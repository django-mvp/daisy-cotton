"""Keyboard, focus and accessibility behaviour of the components built on native
elements, checked in Chromium (FS-001 US-15).

The components ship no script. Their keyboard support comes from native
elements (a disclosure, a radio group, a popover, a dialog, a checkbox) and
daisyUI's CSS, so a change to either can break it while every markup test
stays green. Each test renders a component, loads it in Chromium with
daisyUI, the Tailwind browser build and axe-core, and drives it from the
keyboard.

These tests are marked ``e2e`` and need Chromium
(``uv run playwright install chromium``) and network access, since the three
stylesheets and scripts are downloaded once per run. Without Chromium they
skip. Run them alone with ``uv run pytest -m e2e``.

Pages render with reduced motion. daisyUI animates a submenu's opening and a
menu entry's focus background, and headless Chromium does not reliably finish
those transitions, so each state is read with animation off.

axe-core runs the WCAG 2.2 A and AA rules except colour contrast: the colours
come from the daisyUI theme a project chooses, not from these components.

Not covered here: the megamenu below daisyUI's small breakpoint, whose
vertical layout comes from a ``max-sm:`` variant that only a project's own
Tailwind build with the daisyUI plugin generates, and the browser behaviour of
the components other than these seven.
"""

import urllib.request
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page

pytestmark = pytest.mark.e2e

DAISYUI = "https://cdn.jsdelivr.net/npm/daisyui@5.8.3/daisyui.css"
TAILWIND = (
    "https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4.3.5/dist/index.global.js"
)
AXE = "https://cdn.jsdelivr.net/npm/axe-core@4.14.1/axe.min.js"

DOCUMENT = """<!doctype html>
<html lang="en" data-theme="light">
<head>
<title>Component</title>
<link rel="stylesheet" href="{daisyui}">
<script src="{tailwind}"></script>
</head>
<body>{body}</body>
</html>"""

# The accessible name of the focused element: its label, else its text.
FOCUSED = """() => {
  const element = document.activeElement;
  if (element === document.body) return null;
  return (element.getAttribute("aria-label") || element.textContent).trim();
}"""
FOCUS_STYLE = """(selector) => {
  const style = getComputedStyle(document.querySelector(selector));
  return [style.outlineStyle, style.outlineWidth, style.backgroundColor, style.boxShadow];
}"""
AXE_VIOLATIONS = """async () => {
  const result = await axe.run(document, {
    runOnly: {type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]},
    rules: {"color-contrast": {enabled: false}},
  });
  return result.violations.map((violation) => violation.id);
}"""
POPOVER_OPEN = "(id) => document.getElementById(id).matches(':popover-open')"


@pytest.fixture(scope="session")
def assets() -> dict[str, bytes]:
    """daisyUI, the Tailwind browser build and axe-core, downloaded once."""
    return {
        url: urllib.request.urlopen(url, timeout=60).read()  # noqa: S310
        for url in (DAISYUI, TAILWIND, AXE)
    }


@pytest.fixture(scope="session")
def chromium(playwright) -> Iterator[Browser]:
    if not Path(playwright.chromium.executable_path).exists():
        pytest.skip(
            "Chromium is not installed: run `uv run playwright install chromium`"
        )
    browser = playwright.chromium.launch()
    yield browser
    browser.close()


@pytest.fixture
def show(chromium, assets, cotton_render_string) -> Iterator[Callable[..., Page]]:
    """Render Cotton markup and open it in Chromium, ready for the keyboard."""
    contexts = []

    def open_component(markup: str, width: int = 1280) -> Page:
        context = chromium.new_context(
            viewport={"width": width, "height": 800}, reduced_motion="reduce"
        )
        contexts.append(context)
        page = context.new_page()

        def fulfil(route):
            body = assets[route.request.url]
            kind = (
                "text/css" if route.request.url.endswith(".css") else "text/javascript"
            )
            route.fulfill(body=body, content_type=kind)

        page.route(lambda url: url in assets, fulfil)
        page.set_content(
            DOCUMENT.format(
                daisyui=DAISYUI,
                tailwind=TAILWIND,
                body=cotton_render_string(markup),
            )
        )
        # The Tailwind build writes its stylesheet after the page loads.
        page.wait_for_function(
            "[...document.querySelectorAll('style')]"
            ".some((style) => style.textContent.includes('tailwindcss'))"
        )
        return page

    yield open_component
    for context in contexts:
        context.close()


def tab_order(page: Page, presses: int) -> list[str | None]:
    """The name of each element focused by pressing Tab ``presses`` times."""
    names = []
    for _ in range(presses):
        page.keyboard.press("Tab")
        names.append(page.evaluate(FOCUSED))
    return names


def press(page: Page, *keys: str) -> str | None:
    """Press each key in turn and return the name of the element then focused."""
    for key in keys:
        page.keyboard.press(key)
    return page.evaluate(FOCUSED)


def shows_focus(page: Page, selector: str, focus_key: str = "Tab") -> bool:
    """Whether the element at ``selector`` looks different once the key focuses it."""
    before = page.evaluate(FOCUS_STYLE, selector)
    page.keyboard.press(focus_key)
    return page.evaluate(FOCUS_STYLE, selector) != before


@pytest.fixture
def axe_violations(assets) -> Callable[[Page], list[str]]:
    """The WCAG rules a page breaks, by axe-core rule id."""

    def violations(page: Page) -> list[str]:
        page.add_script_tag(content=assets[AXE].decode())
        return page.evaluate(AXE_VIOLATIONS)

    return violations


class TestMenu:
    MENU = (
        '<c-menu><c-menu.item text="Home" href="/home" /><c-menu.item text="Save" />'
        '<c-menu.item text="Archived" disabled />'
        '<c-menu.submenu text="More"><c-menu.item text="Child" href="/child" />'
        "</c-menu.submenu></c-menu>"
    )

    def test_tab_reaches_each_enabled_entry_and_skips_the_disabled_one(self, show):
        assert tab_order(show(self.MENU), 4) == ["Home", "Save", "More", None]

    def test_enter_opens_a_submenu_and_tab_reaches_its_entries(self, show):
        page = show(self.MENU)
        press(page, "Tab", "Tab", "Tab", "Enter")

        assert page.evaluate("document.querySelector('details').open")
        assert press(page, "Tab") == "Child"

    def test_a_closed_submenu_hides_its_entries_from_tab(self, show):
        page = show(self.MENU)

        assert "Child" not in tab_order(page, 5)

    def test_a_focused_entry_shows_a_focus_style(self, show):
        assert shows_focus(show(self.MENU), "a[href='/home']")

    def test_no_accessibility_violations(self, show, axe_violations):
        assert axe_violations(show(self.MENU)) == []


class TestTabs:
    BUTTONS = (
        '<c-tabs><c-tabs.tab text="One" active /><c-tabs.tab text="Two" />'
        '<c-tabs.tab text="Archived" disabled /></c-tabs>'
    )
    RADIOS = (
        '<c-tabs radio><c-tabs.tab name="g" text="One" active>panel one</c-tabs.tab>'
        '<c-tabs.tab name="g" text="Two">panel two</c-tabs.tab>'
        '<c-tabs.tab name="g" text="Three" disabled>panel three</c-tabs.tab></c-tabs>'
    )

    def test_tab_reaches_each_enabled_button_tab_and_skips_the_disabled_one(self, show):
        assert tab_order(show(self.BUTTONS), 3) == ["One", "Two", None]

    def test_radio_tabs_are_one_tab_stop_on_the_checked_tab(self, show):
        assert tab_order(show(self.RADIOS), 2) == ["One", None]

    def test_an_arrow_key_selects_the_next_radio_tab_and_shows_its_panel(self, show):
        page = show(self.RADIOS)

        assert press(page, "Tab", "ArrowRight") == "Two"
        assert page.get_by_text("panel two").is_visible()
        assert not page.get_by_text("panel one").is_visible()

    def test_the_arrow_keys_skip_a_disabled_radio_tab(self, show):
        assert press(show(self.RADIOS), "Tab", "ArrowRight", "ArrowRight") == "One"

    def test_a_focused_radio_tab_shows_a_focus_style(self, show):
        assert shows_focus(show(self.RADIOS), "input[aria-label='One']")

    def test_a_focused_button_tab_shows_a_focus_style(self, show):
        assert shows_focus(show(self.BUTTONS), "button")

    @pytest.mark.parametrize("shape", ["BUTTONS", "RADIOS"])
    def test_no_accessibility_violations(self, show, axe_violations, shape):
        assert axe_violations(show(getattr(self, shape))) == []


class TestMegamenu:
    MEGAMENU = (
        '<c-megamenu id="site">'
        '<c-megamenu.item megamenu="site" key="products" text="Products">'
        '<a href="/alpha">Alpha</a></c-megamenu.item>'
        '<c-megamenu.item megamenu="site" key="docs" text="Docs">'
        '<a href="/beta">Beta</a></c-megamenu.item></c-megamenu>'
    )

    def test_tab_reaches_each_item(self, show):
        assert tab_order(show(self.MEGAMENU), 2) == ["Products", "Docs"]

    def test_enter_opens_an_item_panel_and_tab_moves_into_it(self, show):
        page = show(self.MEGAMENU)
        press(page, "Tab", "Enter")

        assert page.evaluate(POPOVER_OPEN, "site-products")
        assert press(page, "Tab") == "Alpha"

    def test_escape_closes_the_panel_and_returns_focus_to_its_item(self, show):
        page = show(self.MEGAMENU)

        assert press(page, "Tab", "Enter", "Tab", "Escape") == "Products"
        assert not page.evaluate(POPOVER_OPEN, "site-products")

    def test_a_focused_item_shows_a_focus_style(self, show):
        assert shows_focus(show(self.MEGAMENU), "button[popovertarget='site-products']")

    def test_no_accessibility_violations(self, show, axe_violations):
        assert axe_violations(show(self.MEGAMENU)) == []


class TestDropdown:
    DROPDOWN = (
        '<c-dropdown id="options" text="Options"><c-menu>'
        '<c-menu.item text="Edit" href="/edit" /></c-menu></c-dropdown>'
    )

    def test_enter_opens_the_panel_and_tab_moves_into_it(self, show):
        page = show(self.DROPDOWN)
        press(page, "Tab", "Enter")

        assert page.evaluate(POPOVER_OPEN, "options")
        assert press(page, "Tab") == "Edit"

    def test_escape_closes_the_panel_and_returns_focus_to_the_trigger(self, show):
        page = show(self.DROPDOWN)

        assert press(page, "Tab", "Enter", "Escape") == "Options"
        assert not page.evaluate(POPOVER_OPEN, "options")

    def test_the_closed_panel_is_not_a_tab_stop(self, show):
        assert tab_order(show(self.DROPDOWN), 2) == ["Options", None]

    def test_a_focused_trigger_shows_a_focus_style(self, show):
        assert shows_focus(show(self.DROPDOWN), "button[popovertarget='options']")

    def test_no_accessibility_violations(self, show, axe_violations):
        page = show(self.DROPDOWN)
        press(page, "Tab", "Enter")

        assert axe_violations(page) == []


class TestModal:
    MODAL = (
        '<button type="button" onclick="document.getElementById(\'confirm\').showModal()">'
        "Open</button>"
        '<c-modal id="confirm" title="Confirm" closable><p>Body</p>'
        '<c-slot name="actions"><button type="button">Keep</button></c-slot></c-modal>'
    )
    IS_OPEN = "document.getElementById('confirm').open"

    def test_opening_moves_focus_into_the_dialog(self, show):
        assert press(show(self.MODAL), "Tab", "Enter") == "Close"

    def test_tab_stays_inside_the_open_dialog(self, show):
        page = show(self.MODAL)
        press(page, "Tab", "Enter")

        assert "Open" not in tab_order(page, 4)

    def test_escape_closes_it_and_returns_focus_to_the_opener(self, show):
        page = show(self.MODAL)

        assert press(page, "Tab", "Enter", "Escape") == "Open"
        assert not page.evaluate(self.IS_OPEN)

    def test_the_close_button_closes_it_from_the_keyboard(self, show):
        page = show(self.MODAL)

        assert press(page, "Tab", "Enter", "Enter") == "Open"
        assert not page.evaluate(self.IS_OPEN)

    def test_no_accessibility_violations(self, show, axe_violations):
        page = show(self.MODAL)
        press(page, "Tab", "Enter")

        assert axe_violations(page) == []


class TestCollapse:
    COLLAPSE = (
        '<c-collapse title="Details">Hidden <a href="/inside">inside</a></c-collapse>'
    )

    def test_the_content_stays_out_of_reach_until_enter_opens_it(self, show):
        page = show(self.COLLAPSE)

        assert tab_order(page, 2) == ["Details", None]
        assert not page.get_by_role("link").is_visible()

    def test_enter_opens_it_and_tab_reaches_its_content(self, show):
        page = show(self.COLLAPSE)
        press(page, "Tab", "Enter")

        assert page.get_by_role("link").is_visible()
        assert press(page, "Tab") == "inside"

    def test_the_focused_title_shows_a_focus_outline(self, show):
        assert shows_focus(show(self.COLLAPSE), "summary")

    def test_no_accessibility_violations(self, show, axe_violations):
        assert axe_violations(show(self.COLLAPSE)) == []


class TestDrawer:
    DRAWER = (
        '<c-drawer id="nav"><c-drawer.button drawer="nav">Open</c-drawer.button>'
        '<c-slot name="side"><ul class="menu bg-base-200 min-h-full w-60">'
        '<li><a href="/side">Side</a></li></ul></c-slot></c-drawer>'
    )

    def test_tab_reaches_the_toggle_and_the_closed_side_is_not_a_tab_stop(self, show):
        assert tab_order(show(self.DRAWER), 2) == ["Toggle sidebar", None]

    def test_the_drawer_button_shows_focus_while_the_toggle_has_it(self, show):
        assert shows_focus(show(self.DRAWER), "label.drawer-button")

    def test_space_opens_the_side_and_tab_reaches_it(self, show):
        page = show(self.DRAWER)
        press(page, "Tab", "Space")

        assert page.get_by_role("link", name="Side").is_visible()
        assert press(page, "Tab") == "Side"

    def test_no_accessibility_violations(self, show, axe_violations):
        page = show(self.DRAWER)
        press(page, "Tab", "Space")

        assert axe_violations(page) == []
