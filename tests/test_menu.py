"""Tests for the <c-menu> family: menu, menu.item, menu.title and menu.submenu.

Sources render through the Cotton compiler as a caller's template would, so
attributes reach ``<c-vars>`` the way they do in a real page.
"""

import pytest


class TestMenuRoot:
    def test_bare_menu_is_a_ul_with_only_the_menu_class(
        self, cotton_render_string_soup
    ):
        ul = cotton_render_string_soup("<c-menu>x</c-menu>").find("ul")
        assert ul is not None
        assert ul["class"] == ["menu"]

    def test_size_adds_the_size_class(self, cotton_render_string_soup):
        ul = cotton_render_string_soup('<c-menu size="sm">x</c-menu>').ul
        assert ul["class"] == ["menu", "menu-sm"]

    def test_size_outside_the_scale_adds_no_class(self, cotton_render_string_soup):
        ul = cotton_render_string_soup('<c-menu size="huge">x</c-menu>').ul
        assert ul["class"] == ["menu"]

    def test_horizontal_adds_the_direction_class(self, cotton_render_string_soup):
        ul = cotton_render_string_soup("<c-menu horizontal>x</c-menu>").ul
        assert ul["class"] == ["menu", "menu-horizontal"]

    def test_horizontal_with_a_breakpoint_is_responsive(
        self, cotton_render_string_soup
    ):
        ul = cotton_render_string_soup('<c-menu horizontal="lg">x</c-menu>').ul
        assert ul["class"] == ["menu", "lg:menu-horizontal"]

    def test_no_horizontal_adds_no_direction_class(self, cotton_render_string):
        html = cotton_render_string("<c-menu>x</c-menu>")
        assert "horizontal" not in html
        assert "menu-vertical" not in html

    def test_paged_adds_menu_paged(self, cotton_render_string_soup):
        ul = cotton_render_string_soup("<c-menu paged>x</c-menu>").ul
        assert ul["class"] == ["menu", "menu-paged"]

    def test_not_paged_adds_no_paged_class(self, cotton_render_string):
        assert "menu-paged" not in cotton_render_string("<c-menu>x</c-menu>")

    def test_caller_class_is_merged(self, cotton_render_string_soup):
        ul = cotton_render_string_soup('<c-menu class="mine">x</c-menu>').ul
        assert ul["class"] == ["menu", "mine"]

    def test_other_attributes_reach_the_root(self, cotton_render_string_soup):
        ul = cotton_render_string_soup('<c-menu id="m" data-x="1">x</c-menu>').ul
        assert ul["id"] == "m"
        assert ul["data-x"] == "1"

    def test_slot_content_is_inside_the_list(self, cotton_render_string_soup):
        ul = cotton_render_string_soup("<c-menu><li>one</li></c-menu>").ul
        assert ul.find("li").text == "one"


class TestMenuItem:
    def test_link_item_with_active_marks_the_link_as_current(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-menu.item href="/a" text="A" active />')
        li = soup.li
        a = li.a
        assert a["href"] == "/a"
        assert a["class"] == ["menu-active"]
        assert a["aria-current"] == "page"
        assert a.text.strip() == "A"
        assert not li.get("class")

    def test_link_item_that_is_not_active_has_no_active_marks(
        self, cotton_render_string_soup
    ):
        a = cotton_render_string_soup('<c-menu.item href="/a" text="A" />').a
        assert not a.get("class")
        assert "aria-current" not in a.attrs

    def test_item_without_href_renders_a_button(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-menu.item text="Go" />')
        button = soup.li.button
        assert button["type"] == "button"
        assert button.text.strip() == "Go"
        assert soup.find("a") is None

    def test_active_button_is_marked_current_within_its_set(
        self, cotton_render_string_soup
    ):
        button = cotton_render_string_soup('<c-menu.item text="Go" active />').button
        assert button["class"] == ["menu-active"]
        assert button["aria-current"] == "true"

    def test_button_that_is_not_active_has_no_active_marks(
        self, cotton_render_string_soup
    ):
        button = cotton_render_string_soup('<c-menu.item text="Go" />').button
        assert not button.get("class")
        assert "aria-current" not in button.attrs

    def test_disabled_link_is_a_role_link_without_href_or_tabindex(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-menu.item href="/a" text="A" disabled />')
        li = soup.li
        assert li["class"] == ["menu-disabled"]
        a = li.a
        assert a["role"] == "link"
        assert a["aria-disabled"] == "true"
        assert "href" not in a.attrs
        assert "tabindex" not in a.attrs

    def test_disabled_button_uses_the_native_attribute(self, cotton_render_string_soup):
        li = cotton_render_string_soup('<c-menu.item text="Go" disabled />').li
        assert li["class"] == ["menu-disabled"]
        assert li.button.has_attr("disabled")
        assert "aria-disabled" not in li.button.attrs

    def test_enabled_items_carry_no_disabled_marks(self, cotton_render_string):
        html = cotton_render_string(
            '<c-menu.item href="/a" text="A" /><c-menu.item text="B" />'
        )
        assert "menu-disabled" not in html
        assert "disabled" not in html
        assert "role=" not in html

    def test_several_active_items_each_render_as_given(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu><c-menu.item href="/a" text="A" active />'
            '<c-menu.item href="/b" text="B" active />'
            '<c-menu.item href="/c" text="C" /></c-menu>'
        )
        assert len(soup.select("a.menu-active")) == 2
        assert len(soup.select('a[aria-current="page"]')) == 2

    def test_icon_is_rendered_and_hidden_from_assistive_tech(
        self, cotton_render_string_soup
    ):
        a = cotton_render_string_soup(
            '<c-menu.item href="/a" text="A" icon="fa fa-home" />'
        ).a
        icon = a.find("i")
        assert icon["class"][:2] == ["fa", "fa-home"]
        assert icon["aria-hidden"] == "true"

    def test_item_class_reaches_the_link_and_not_the_list_item_or_icon(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup(
            '<c-menu.item href="/a" text="A" icon="fa fa-home" class="mine" />'
        ).li
        assert li.a["class"] == ["mine"]
        assert not li.get("class")
        assert "mine" not in li.find("i")["class"]

    def test_item_class_reaches_the_button(self, cotton_render_string_soup):
        li = cotton_render_string_soup('<c-menu.item text="Go" class="mine" />').li
        assert li.button["class"] == ["mine"]
        assert not li.get("class")

    def test_item_class_is_merged_with_the_active_class(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-menu.item href="/a" text="A" active class="mine" />'
            '<c-menu.item text="B" active class="mine" />'
        )
        assert soup.a["class"] == ["menu-active", "mine"]
        assert soup.button["class"] == ["menu-active", "mine"]

    def test_other_attributes_land_on_the_link(self, cotton_render_string_soup):
        li = cotton_render_string_soup(
            '<c-menu.item href="/a" text="A" target="_blank" rel="noopener"'
            ' hx-get="/b" data-tip="A" id="i" />'
        ).li
        a = li.a
        assert a["target"] == "_blank"
        assert a["rel"] == ["noopener"]
        assert a["hx-get"] == "/b"
        assert a["data-tip"] == "A"
        assert a["id"] == "i"
        assert li.attrs == {}

    def test_other_attributes_land_on_the_button(self, cotton_render_string_soup):
        li = cotton_render_string_soup(
            '<c-menu.item text="Go" hx-post="/b" data-x="1" />'
        ).li
        assert li.button["hx-post"] == "/b"
        assert li.button["data-x"] == "1"
        assert li.attrs == {}

    def test_type_and_form_make_the_button_submit_a_form(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-menu.item text="Sign out" type="submit" form="sign-out" />'
        )
        buttons = soup.find_all("button")
        assert len(buttons) == 1
        assert buttons[0].attrs == {"type": "submit", "form": "sign-out"}

    def test_disabled_item_keeps_the_callers_class_off_the_list_item(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup(
            '<c-menu.item href="/a" text="A" disabled class="mine" />'
        ).li
        assert li["class"] == ["menu-disabled"]
        assert li.a["class"] == ["mine"]

    def test_hand_written_list_item_carries_its_own_class_beside_items(
        self, cotton_render_string_soup
    ):
        ul = cotton_render_string_soup(
            '<c-menu><c-menu.item href="/a" text="A" />'
            '<li class="mine"><a href="/b">B</a></li></c-menu>'
        ).ul
        first, second = ul.find_all("li", recursive=False)
        assert not first.get("class")
        assert second["class"] == ["mine"]
        assert second.a["href"] == "/b"

    def test_aria_label_lands_on_the_inner_link(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.item href="/a" icon="fa fa-home" aria-label="Home" />'
        )
        assert soup.a["aria-label"] == "Home"
        assert "aria-label" not in soup.li.attrs

    def test_aria_label_lands_on_the_inner_button(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.item icon="fa fa-home" aria-label="Home" />'
        )
        assert soup.button["aria-label"] == "Home"
        assert "aria-label" not in soup.li.attrs

    def test_no_aria_label_writes_none(self, cotton_render_string):
        assert "aria-label" not in cotton_render_string('<c-menu.item text="A" />')

    def test_slot_content_follows_the_text(self, cotton_render_string_soup):
        a = cotton_render_string_soup(
            '<c-menu.item href="/a" text="A"><b>2</b></c-menu.item>'
        ).a
        assert a.text.strip().replace("\n", "").replace(" ", "") == "A2"


class TestMenuTitle:
    def test_title_is_a_list_item_with_the_menu_title_class(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup('<c-menu.title text="Docs" />').li
        assert li["class"] == ["menu-title"]
        assert li.text.strip() == "Docs"

    def test_title_holds_no_interactive_element(self, cotton_render_string_soup):
        li = cotton_render_string_soup('<c-menu.title text="Docs" />').li
        assert li.find(["a", "button", "input", "summary"]) is None

    def test_class_and_attributes_land_on_the_list_item(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup(
            '<c-menu.title text="Docs" class="mine" id="t" />'
        ).li
        assert li["class"] == ["menu-title", "mine"]
        assert li["id"] == "t"

    def test_slot_content_follows_the_text(self, cotton_render_string_soup):
        li = cotton_render_string_soup(
            '<c-menu.title text="Docs"><b>x</b></c-menu.title>'
        ).li
        assert li.b.text == "x"


class TestMenuDivider:
    def test_divider_is_an_empty_list_item(self, cotton_render_string_soup):
        ul = cotton_render_string_soup(
            '<c-menu><c-menu.item text="A" /><c-menu.divider />'
            '<c-menu.item text="B" /></c-menu>'
        ).ul
        divider = ul.find_all("li", recursive=False)[1]
        assert divider.decode_contents() == ""
        assert not divider.get("class")

    def test_divider_is_hidden_from_assistive_technology(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup("<c-menu.divider />").li
        assert li["aria-hidden"] == "true"

    def test_class_and_attributes_land_on_the_list_item(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup('<c-menu.divider class="mine" id="d" />').li
        assert li["class"] == ["mine"]
        assert li["id"] == "d"
        assert li.decode_contents() == ""


class TestMenuSubmenu:
    def test_renders_details_summary_and_a_list(self, cotton_render_string_soup):
        li = cotton_render_string_soup(
            '<c-menu.submenu text="More"><li>x</li></c-menu.submenu>'
        ).li
        details = li.details
        assert details.summary.text.strip() == "More"
        assert details.ul.li.text == "x"

    def test_closed_by_default(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.submenu text="More">x</c-menu.submenu>'
        )
        assert not soup.details.has_attr("open")

    def test_open_adds_the_open_attribute(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.submenu text="More" open>x</c-menu.submenu>'
        )
        assert soup.details.has_attr("open")

    def test_submenu_nests_inside_a_submenu(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.submenu text="One" open>'
            '<c-menu.submenu text="Two" open><c-menu.item text="Leaf" /></c-menu.submenu>'
            "</c-menu.submenu>"
        )
        assert len(soup.find_all("details")) == 2
        inner = soup.details.ul.find("details")
        assert inner.summary.text.strip() == "Two"
        assert inner.ul.button.text.strip() == "Leaf"

    def test_icon_is_shown_in_the_summary(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.submenu text="More" icon="fa fa-plus">x</c-menu.submenu>'
        )
        icon = soup.summary.find("i")
        assert icon["class"][:2] == ["fa", "fa-plus"]
        assert icon["aria-hidden"] == "true"

    def test_text_slot_puts_markup_in_the_summary_after_the_icon(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-menu.submenu icon="fa fa-book">'
            '<c-slot name="text"><span class="is-drawer-close:hidden">Docs</span>'
            '<span class="badge">3</span></c-slot>'
            "<li>x</li></c-menu.submenu>"
        )
        summary = soup.summary
        children = summary.find_all(recursive=False)
        assert [child.name for child in children] == ["i", "span", "span"]
        assert children[1]["class"] == ["is-drawer-close:hidden"]
        assert children[2].text == "3"
        assert soup.details.ul.li.text == "x"

    def test_class_and_attributes_land_on_the_list_item(
        self, cotton_render_string_soup
    ):
        li = cotton_render_string_soup(
            '<c-menu.submenu text="More" class="mine" id="s">x</c-menu.submenu>'
        ).li
        assert li["class"] == ["mine"]
        assert li["id"] == "s"
        assert not li.details.get("class")


class TestMenuPageContext:
    def test_page_active_does_not_mark_an_item_current(self, cotton_render_string):
        html = cotton_render_string('<c-menu.item text="A" />', {"active": "x"})
        assert "menu-active" not in html
        assert "aria-current" not in html

    def test_page_disabled_does_not_disable_an_item(self, cotton_render_string_soup):
        li = cotton_render_string_soup(
            '<c-menu.item text="A" />', {"disabled": True}
        ).li
        assert "menu-disabled" not in li.get("class", [])
        assert li.button.get("disabled") is None

    def test_page_href_does_not_turn_an_item_into_a_link(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-menu.item text="A" />', {"href": "/leak"})
        assert soup.a is None
        assert soup.button is not None

    def test_page_open_does_not_expand_a_submenu(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-menu.submenu text="M" />', {"open": True})
        assert soup.details.get("open") is None


class TestMenuSubmenuIconIsolation:
    def test_the_callers_class_does_not_reach_the_icon(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-menu.submenu text="M" icon="x" class="mine">x</c-menu.submenu>'
        )
        assert "mine" in soup.li["class"]
        assert "mine" not in soup.summary.find("i")["class"]


class TestMenuItemIconPosition:
    @pytest.mark.parametrize("source", ['href="/a"', ""])
    def test_the_icon_comes_before_the_text(self, cotton_render_string_soup, source):
        """FS-003 US-1, scenario 3, for a link and for a button."""
        soup = cotton_render_string_soup(
            f'<c-menu.item {source} icon="bi bi-gear" text="Docs" />'
        )

        entry = soup.a or soup.button
        parts = [part for part in entry.children if part.name or part.strip()]
        assert parts[0].name == "i"
        assert parts[1].strip() == "Docs"
