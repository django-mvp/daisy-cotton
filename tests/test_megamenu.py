"""Tests for the <c-megamenu> and <c-megamenu.item> components.

Sources render through the Cotton compiler as a caller's template would, so
attributes reach ``<c-vars>`` the way they do in a real page.
"""


class TestMegamenuRoot:
    def test_root_is_a_popover_nav_with_the_id(self, cotton_render_string_soup):
        nav = cotton_render_string_soup('<c-megamenu id="mm">x</c-megamenu>').nav
        assert nav["id"] == "mm"
        assert nav.has_attr("popover")
        assert nav["class"][:2] == ["megamenu", "max-sm:megamenu-vertical"]

    def test_root_holds_the_active_indicator_and_the_slot(
        self, cotton_render_string_soup
    ):
        nav = cotton_render_string_soup(
            '<c-megamenu id="mm"><b>marker</b></c-megamenu>'
        ).nav
        assert nav.find("span", class_="megamenu-active") is not None
        assert nav.b.get_text() == "marker"

    def test_wide_and_full_add_their_classes(self, cotton_render_string_soup):
        wide = cotton_render_string_soup('<c-megamenu id="mm" wide>x</c-megamenu>').nav
        full = cotton_render_string_soup('<c-megamenu id="mm" full>x</c-megamenu>').nav
        assert "megamenu-wide" in wide["class"]
        assert "megamenu-full" in full["class"]

    def test_wide_and_full_are_absent_by_default(self, cotton_render_string):
        html = cotton_render_string('<c-megamenu id="mm">x</c-megamenu>')
        assert "megamenu-wide" not in html
        assert "megamenu-full" not in html

    def test_size_adds_the_size_class_and_unknown_size_none(
        self, cotton_render_string_soup
    ):
        md = cotton_render_string_soup(
            '<c-megamenu id="mm" size="md">x</c-megamenu>'
        ).nav
        odd = cotton_render_string_soup(
            '<c-megamenu id="mm" size="huge">x</c-megamenu>'
        ).nav
        assert "megamenu-md" in md["class"]
        assert not any(c.startswith("megamenu-h") for c in odd["class"])

    def test_class_and_attributes_reach_the_root(self, cotton_render_string_soup):
        nav = cotton_render_string_soup(
            '<c-megamenu id="mm" class="mine" data-x="1">x</c-megamenu>'
        ).nav
        assert "mine" in nav["class"]
        assert nav["data-x"] == "1"

    def test_caller_aria_label_replaces_the_default_once(
        self, cotton_render_string, cotton_render_string_soup
    ):
        html = cotton_render_string(
            '<c-megamenu id="mm" aria-label="Shop">x</c-megamenu>'
        )
        assert html.count("aria-label=") == 1
        soup = cotton_render_string_soup(
            '<c-megamenu id="mm" aria-label="Shop">x</c-megamenu>'
        )
        assert soup.nav["aria-label"] == "Shop"


class TestMegamenuToggle:
    def test_toggle_is_a_button_hidden_from_small_up_and_pointing_at_the_id(
        self, cotton_render_string_soup
    ):
        button = cotton_render_string_soup('<c-megamenu id="mm">x</c-megamenu>').button
        assert button is not None
        assert button["type"] == "button"
        assert button["popovertarget"] == "mm"
        assert "sm:hidden" in button["class"]
        assert "btn" in button["class"]

    def test_toggle_stays_a_plain_button_when_the_megamenu_is_full_or_sized(
        self, cotton_render_string_soup
    ):
        for attrs in ("full", 'size="md"', "full size='md'"):
            button = cotton_render_string_soup(
                f'<c-megamenu id="mm" {attrs}>x</c-megamenu>'
            ).button
            assert button.name == "button"
            assert "btn-block" not in button["class"]
            assert "btn-md" not in button["class"]

    def test_toggle_stays_a_button_when_the_page_context_has_an_href(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-megamenu id="mm">x</c-megamenu>', context={"href": "/somewhere"}
        )
        assert soup.button is not None
        assert soup.find("a") is None


class TestMegamenuItem:
    THREE = (
        '<c-megamenu id="mm">'
        '<c-megamenu.item megamenu="mm" key="a" text="A">panel a</c-megamenu.item>'
        '<c-megamenu.item megamenu="mm" key="b" text="B">panel b</c-megamenu.item>'
        '<c-megamenu.item megamenu="mm" key="c" text="C">panel c</c-megamenu.item>'
        "</c-megamenu>"
    )

    @staticmethod
    def item_buttons(soup):
        return [b for b in soup.find_all("button") if b.has_attr("popovertarget")][1:]

    def test_each_button_targets_the_id_of_its_own_following_panel(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(self.THREE)
        buttons = self.item_buttons(soup)
        assert [b["type"] for b in buttons] == ["button"] * 3
        assert [b.get_text(strip=True) for b in buttons] == ["A", "B", "C"]
        for button in buttons:
            panel = button.find_next_sibling()
            assert panel.name == "div"
            assert panel.has_attr("popover")
            assert panel["id"] == button["popovertarget"]

    def test_panel_id_is_the_megamenu_id_and_the_key(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(self.THREE)
        ids = [b["popovertarget"] for b in self.item_buttons(soup)]
        assert ids == ["mm-a", "mm-b", "mm-c"]

    def test_panels_hold_the_slot(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(self.THREE)
        assert [
            b.find_next_sibling().get_text(strip=True) for b in self.item_buttons(soup)
        ] == ["panel a", "panel b", "panel c"]

    def test_no_id_repeats_in_the_page(self, cotton_render_string_soup):
        ids = [t["id"] for t in cotton_render_string_soup(self.THREE).find_all(id=True)]
        assert len(ids) == len(set(ids))

    def test_two_megamenus_with_different_ids_share_no_id(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            self.THREE + self.THREE.replace('"mm"', '"other"')
        )
        ids = [t["id"] for t in soup.find_all(id=True)]
        assert len(ids) == len(set(ids))
        assert {"mm", "other", "mm-a", "other-a"} <= set(ids)

    def test_class_reaches_the_panel_and_no_static_expanded_state_is_written(
        self, cotton_render_string, cotton_render_string_soup
    ):
        markup = (
            '<c-megamenu.item megamenu="mm" key="a" text="A" class="mine" data-x="1" />'
        )
        html = cotton_render_string(markup)
        panel = cotton_render_string_soup(markup).find("div")
        assert "mine" in panel["class"]
        assert panel["data-x"] == "1"
        assert "aria-expanded" not in html


class TestMegamenuItemSharedId:
    def test_an_item_in_a_megamenu_uses_its_id_for_button_and_panel(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-megamenu id="site"><c-megamenu.item key="docs" text="Docs">'
            "x</c-megamenu.item></c-megamenu>"
        )
        assert soup.find_all("button")[-1]["popovertarget"] == "site-docs"
        assert soup.find("div", id="site-docs") is not None

    def test_a_component_between_megamenu_and_item_does_not_matter(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-megamenu id="site"><c-card id="x"><c-megamenu.item key="docs" '
            'text="Docs">x</c-megamenu.item></c-card></c-megamenu>'
        )
        assert soup.find_all("button")[-1]["popovertarget"] == "site-docs"

    def test_an_items_own_megamenu_wins(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-megamenu id="site"><c-megamenu.item megamenu="other" key="docs" '
            'text="Docs">x</c-megamenu.item></c-megamenu>'
        )
        assert soup.find_all("button")[-1]["popovertarget"] == "other-docs"

    def test_an_item_outside_a_megamenu_renders_as_today(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-megamenu.item megamenu="mm" key="a" text="A">x</c-megamenu.item>'
        )
        assert soup.find_all("button")[-1]["popovertarget"] == "mm-a"

    def test_the_annotations_say_the_id_is_shared_and_taken(self):
        from pathlib import Path

        import daisy_cotton

        root = Path(next(iter(daisy_cotton.__path__))) / "templates/cotton/megamenu"
        assert (
            "shares its id with the megamenu.item" in (root / "index.html").read_text()
        )
        item = (root / "item.html").read_text()
        assert "Taken from the enclosing megamenu" in item
        assert "megamenu:text | required" not in item
