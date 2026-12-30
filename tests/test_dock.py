"""Tests for the <c-dock> and <c-dock.item> components.

Sources render through the Cotton compiler as a caller's template would, so
attributes reach ``<c-vars>`` the way they do in a real page.
"""


class TestDockRoot:
    def test_root_is_a_nav_with_the_dock_class(self, cotton_render_string_soup):
        nav = cotton_render_string_soup("<c-dock>x</c-dock>").find("nav")
        assert nav is not None
        assert nav["class"] == ["dock"]

    def test_size_and_caller_class_are_the_only_extra_classes(
        self, cotton_render_string_soup
    ):
        nav = cotton_render_string_soup('<c-dock size="sm" class="mine">x</c-dock>').nav
        assert nav["class"] == ["dock", "mine", "dock-sm"]

    def test_unknown_size_adds_no_class(self, cotton_render_string_soup):
        nav = cotton_render_string_soup('<c-dock size="huge">x</c-dock>').nav
        assert nav["class"] == ["dock"]

    def test_other_attributes_reach_the_root(self, cotton_render_string_soup):
        nav = cotton_render_string_soup('<c-dock id="bar" data-x="1">x</c-dock>').nav
        assert nav["id"] == "bar"
        assert nav["data-x"] == "1"

    def test_the_slot_is_rendered_inside(self, cotton_render_string_soup):
        nav = cotton_render_string_soup("<c-dock><b>marker</b></c-dock>").nav
        assert nav.b.get_text() == "marker"

    def test_caller_aria_label_replaces_the_default_once(
        self, cotton_render_string, cotton_render_string_soup
    ):
        html = cotton_render_string('<c-dock aria-label="Tabs bar">x</c-dock>')
        assert html.count("aria-label=") == 1
        assert (
            cotton_render_string_soup('<c-dock aria-label="Tabs bar">x</c-dock>').nav[
                "aria-label"
            ]
            == "Tabs bar"
        )


class TestDockItemLink:
    def test_active_link_has_dock_active_and_aria_current(
        self, cotton_render_string_soup
    ):
        a = cotton_render_string_soup('<c-dock.item href="/" label="Home" active />').a
        assert "dock-active" in a["class"]
        assert a["aria-current"] == "page"
        assert a["href"] == "/"

    def test_inactive_link_has_neither(self, cotton_render_string_soup):
        a = cotton_render_string_soup('<c-dock.item href="/" label="Home" />').a
        assert "dock-active" not in a["class"]
        assert not a.has_attr("aria-current")

    def test_label_sits_in_dock_label(self, cotton_render_string_soup):
        a = cotton_render_string_soup('<c-dock.item href="/" label="Home" />').a
        assert a.find("span", class_="dock-label").get_text() == "Home"

    def test_no_label_emits_no_dock_label(self, cotton_render_string_soup):
        a = cotton_render_string_soup(
            '<c-dock.item href="/" icon="i-home" aria-label="Home" />'
        ).a
        assert a.find(class_="dock-label") is None

    def test_icon_is_hidden_from_assistive_technology(self, cotton_render_string_soup):
        i = cotton_render_string_soup(
            '<c-dock.item href="/" icon="i-home" label="Home" />'
        ).i
        assert i["aria-hidden"] == "true"
        assert "i-home" in i["class"]

    def test_item_class_does_not_reach_the_icon(self, cotton_render_string_soup):
        i = cotton_render_string_soup(
            '<c-dock.item href="/" icon="i-home" class="mine" label="Home" />'
        ).i
        assert "mine" not in i["class"]

    def test_icon_only_item_is_named_by_the_callers_aria_label(
        self, cotton_render_string, cotton_render_string_soup
    ):
        html = cotton_render_string(
            '<c-dock.item href="/" icon="i-home" aria-label="Home" />'
        )
        assert html.count("aria-label=") == 1
        assert (
            cotton_render_string_soup(
                '<c-dock.item href="/" icon="i-home" aria-label="Home" />'
            ).a["aria-label"]
            == "Home"
        )


class TestDockItemButton:
    def test_renders_a_button_of_type_button(self, cotton_render_string_soup):
        button = cotton_render_string_soup('<c-dock.item label="Add" />').button
        assert button["type"] == "button"

    def test_active_button_is_marked_current_within_its_set(
        self, cotton_render_string_soup
    ):
        button = cotton_render_string_soup('<c-dock.item label="Add" active />').button
        assert "dock-active" in button["class"]
        assert button["aria-current"] == "true"

    def test_button_that_is_not_active_has_no_active_marks(
        self, cotton_render_string_soup
    ):
        button = cotton_render_string_soup('<c-dock.item label="Add" />').button
        assert "dock-active" not in button.get("class", [])
        assert not button.has_attr("aria-current")

    def test_label_sits_in_dock_label(self, cotton_render_string_soup):
        button = cotton_render_string_soup('<c-dock.item label="Add" />').button
        assert button.find("span", class_="dock-label").get_text() == "Add"

    def test_icon_is_hidden_from_assistive_technology(self, cotton_render_string_soup):
        i = cotton_render_string_soup('<c-dock.item icon="i-add" label="Add" />').i
        assert i["aria-hidden"] == "true"


class TestDockItemToggle:
    def test_renders_a_label_for_the_drawer(self, cotton_render_string_soup):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" label="Menu" />'
        ).label
        assert label["for"] == "drawer"

    def test_it_is_not_a_tab_stop_and_claims_no_role(self, cotton_render_string_soup):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" label="Menu" />'
        ).label
        assert not label.has_attr("tabindex")
        assert not label.has_attr("role")

    def test_aria_label_is_written_when_a_label_is_given(
        self, cotton_render_string_soup
    ):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" label="Menu" />'
        ).label
        assert label["aria-label"] == "Menu"

    def test_no_label_means_no_aria_label_of_its_own(self, cotton_render_string_soup):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" icon="i-menu" />'
        ).label
        assert not label.has_attr("aria-label")

    def test_icon_only_toggle_takes_the_callers_aria_label(
        self, cotton_render_string, cotton_render_string_soup
    ):
        html = cotton_render_string(
            '<c-dock.item toggle="drawer" icon="i-menu" aria-label="Open menu" />'
        )
        assert html.count("aria-label=") == 1
        assert (
            cotton_render_string_soup(
                '<c-dock.item toggle="drawer" icon="i-menu" aria-label="Open menu" />'
            ).label["aria-label"]
            == "Open menu"
        )

    def test_active_toggle_has_dock_active_and_no_aria_current(
        self, cotton_render_string_soup
    ):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" label="Menu" active />'
        ).label
        assert "dock-active" in label["class"]
        assert not label.has_attr("aria-current")


class TestDockItemPageContext:
    def test_page_active_does_not_mark_an_item_current(self, cotton_render_string_soup):
        button = cotton_render_string_soup(
            '<c-dock.item label="A" />', {"active": "x"}
        ).button
        assert "dock-active" not in button["class"]

    def test_page_href_does_not_turn_an_item_into_a_link(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-dock.item label="A" />', {"href": "/leak"})
        assert soup.a is None
        assert soup.button is not None

    def test_page_toggle_does_not_turn_an_item_into_a_label(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-dock.item label="A" />', {"toggle": "drawer"}
        )
        assert soup.label is None
        assert soup.button is not None


class TestDockItemToggleIcon:
    def test_icon_is_hidden_from_assistive_technology(self, cotton_render_string_soup):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" icon="i-menu" aria-label="Open menu" />'
        ).label
        assert label.find("i")["aria-hidden"] == "true"

    def test_the_items_class_does_not_reach_the_icon(self, cotton_render_string_soup):
        label = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" icon="i-menu" class="mine" label="Menu" />'
        ).label
        assert "mine" in label["class"]
        assert "mine" not in label.find("i")["class"]


class TestDockItemToggleBeatsHref:
    def test_an_item_given_both_is_the_drawer_toggle_and_not_a_link(
        self, cotton_render_string_soup
    ):
        """FS-003 US-12, scenario 4."""
        soup = cotton_render_string_soup(
            '<c-dock.item toggle="drawer" href="/a" label="A" />'
        )

        assert soup.label["for"] == "drawer"
        assert soup.a is None
