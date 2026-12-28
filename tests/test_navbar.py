"""Tests for the <c-navbar> component.

Sources render through the Cotton compiler as a caller's template would, so
attributes and named slots reach the component the way they do in a real page.
"""

import pytest


class TestNavbarRoot:
    def test_root_is_a_nav_with_the_navbar_class(self, cotton_render_string_soup):
        nav = cotton_render_string_soup("<c-navbar>x</c-navbar>").find("nav")
        assert nav is not None
        assert nav["class"] == ["navbar"]

    def test_caller_class_is_merged(self, cotton_render_string_soup):
        nav = cotton_render_string_soup('<c-navbar class="mine">x</c-navbar>').nav
        assert nav["class"] == ["navbar", "mine"]

    def test_caller_aria_label_replaces_the_default_once(
        self, cotton_render_string, cotton_render_string_soup
    ):
        html = cotton_render_string('<c-navbar aria-label="Site">x</c-navbar>')
        assert html.count("aria-label=") == 1
        soup = cotton_render_string_soup('<c-navbar aria-label="Site">x</c-navbar>')
        assert soup.nav["aria-label"] == "Site"

    def test_other_attributes_reach_the_root(self, cotton_render_string_soup):
        nav = cotton_render_string_soup(
            '<c-navbar id="top" data-x="1">x</c-navbar>'
        ).nav
        assert nav["id"] == "top"
        assert nav["data-x"] == "1"

    def test_the_default_slot_is_not_rendered(self, cotton_render_string):
        html = cotton_render_string("<c-navbar><p>body</p></c-navbar>")

        assert "<p>" not in html


class TestNavbarSections:
    def test_each_slot_lands_in_its_section(self, cotton_render_string_soup):
        nav = cotton_render_string_soup(
            "<c-navbar>"
            '<c-slot name="start"><b>s</b></c-slot>'
            '<c-slot name="center"><b>c</b></c-slot>'
            '<c-slot name="end"><b>e</b></c-slot>'
            "</c-navbar>"
        ).nav
        for section, text in (("start", "s"), ("center", "c"), ("end", "e")):
            div = nav.find("div", class_=f"navbar-{section}", recursive=False)
            assert div.b.text == text

    def test_only_the_given_sections_are_emitted(self, cotton_render_string_soup):
        nav = cotton_render_string_soup(
            '<c-navbar><c-slot name="start">s</c-slot></c-navbar>'
        ).nav
        assert nav.find(class_="navbar-start") is not None
        assert nav.find(class_="navbar-center") is None
        assert nav.find(class_="navbar-end") is None

    def test_no_named_slots_emits_no_sections(self, cotton_render_string):
        html = cotton_render_string("<c-navbar>x</c-navbar>")
        assert "navbar-start" not in html
        assert "navbar-center" not in html
        assert "navbar-end" not in html

    def test_an_empty_slot_emits_no_section(self, cotton_render_string):
        html = cotton_render_string(
            '<c-navbar><c-slot name="start"></c-slot>x</c-navbar>'
        )
        assert "navbar-start" not in html

    def test_a_page_variable_named_start_emits_no_section(self, cotton_render_string):
        html = cotton_render_string(
            "<c-navbar>x</c-navbar>",
            {"start": "leak", "center": "leak", "end": "leak"},
        )
        assert "leak" not in html
        assert "navbar-start" not in html

    def test_a_real_slot_wins_over_a_page_variable(self, cotton_render_string):
        html = cotton_render_string(
            '<c-navbar><c-slot name="start">mine</c-slot></c-navbar>',
            {"start": "leak"},
        )
        assert "mine" in html
        assert "leak" not in html


class TestNavbarSectionClasses:
    @pytest.mark.parametrize("section", ["start", "center", "end"])
    def test_the_class_lands_on_its_own_section_only(
        self, cotton_render_string_soup, section
    ):
        sections = ("start", "center", "end")
        slots = "".join(f'<c-slot name="{s}">x</c-slot>' for s in sections)
        nav = cotton_render_string_soup(
            f'<c-navbar {section}_class="mine">{slots}</c-navbar>'
        ).nav

        for name in sections:
            div = nav.find("div", class_=f"navbar-{name}")
            assert ("mine" in div["class"]) is (name == section)

    def test_a_section_class_does_not_draw_an_empty_section(self, cotton_render_string):
        html = cotton_render_string('<c-navbar start_class="mine">x</c-navbar>')

        assert "navbar-start" not in html
        assert "mine" not in html

    def test_a_page_variable_named_start_class_adds_nothing(self, cotton_render_string):
        html = cotton_render_string(
            '<c-navbar><c-slot name="start">s</c-slot></c-navbar>',
            {"start_class": "leak"},
        )

        assert "leak" not in html


class TestNavbarTag:
    @pytest.mark.parametrize("tag", ["nav", "header", "div"])
    def test_an_allowed_tag_is_the_root_element(self, cotton_render_string_soup, tag):
        soup = cotton_render_string_soup(f'<c-navbar tag="{tag}">x</c-navbar>')

        root = soup.find(class_="navbar")
        assert root.name == tag

    @pytest.mark.parametrize("tag", ["", "section", "script"])
    def test_any_other_tag_renders_a_nav(self, cotton_render_string_soup, tag):
        soup = cotton_render_string_soup(f'<c-navbar tag="{tag}">x</c-navbar>')

        assert soup.find(class_="navbar").name == "nav"

    def test_only_a_nav_gets_the_default_name(self, cotton_render_string_soup):
        for tag, named in (("nav", True), ("header", False), ("div", False)):
            root = cotton_render_string_soup(
                f'<c-navbar tag="{tag}">x</c-navbar>'
            ).find(class_="navbar")

            assert root.has_attr("aria-label") is named

    @pytest.mark.parametrize("tag", ["nav", "header", "div"])
    def test_an_explicit_name_is_written_once_on_every_tag(
        self, cotton_render_string, tag
    ):
        html = cotton_render_string(
            f'<c-navbar tag="{tag}" aria-label="Site">x</c-navbar>'
        )

        assert html.count("aria-label=") == 1
        assert 'aria-label="Site"' in html

    def test_a_page_variable_named_tag_changes_nothing(self, cotton_render_string_soup):
        soup = cotton_render_string_soup("<c-navbar>x</c-navbar>", {"tag": "div"})

        assert soup.find(class_="navbar").name == "nav"
