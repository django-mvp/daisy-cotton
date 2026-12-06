"""Prototype: a container shares props with the components inside it."""

import pytest
from django.test import override_settings

from daisy_cotton.provide import InjectError


def radio_names(soup):
    return [i.get("name") for i in soup.find_all("input", type="radio")]


class TestTabs:
    def test_every_tab_takes_the_name_given_once_on_tabs(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-tabs name="settings"><c-tabs.tab text="A">a</c-tabs.tab><c-tabs.tab text="B">b</c-tabs.tab></c-tabs>'
        )
        assert radio_names(soup) == ["settings", "settings"]

    def test_the_name_is_not_printed_on_the_tabs_element(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-tabs name="settings"><c-tabs.tab text="A">a</c-tabs.tab></c-tabs>')
        assert soup.div.get("name") is None

    def test_a_tab_keeps_its_own_name(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-tabs name="settings"><c-tabs.tab name="other" text="A">a</c-tabs.tab></c-tabs>'
        )
        assert radio_names(soup) == ["other"]

    def test_tabs_without_a_name_still_render_buttons(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-tabs><c-tabs.tab text="A" /></c-tabs>')
        assert soup.find("button") is not None and not radio_names(soup)

    def test_a_tab_on_its_own_still_renders_a_button(self, cotton_render_string_soup):
        assert cotton_render_string_soup('<c-tabs.tab text="A" />').find("button") is not None

    def test_a_component_in_between_does_not_matter(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-tabs name="settings"><c-tooltip tip="t"><c-tabs.tab text="A">a</c-tabs.tab></c-tooltip></c-tabs>'
        )
        assert radio_names(soup) == ["settings"]

    def test_the_nearest_tabs_wins(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-tabs name="outer"><c-tabs.tab text="A"><c-tabs name="inner"><c-tabs.tab text="A1">x</c-tabs.tab></c-tabs></c-tabs.tab>'
            '<c-tabs.tab text="B">b</c-tabs.tab></c-tabs>'
        )
        assert sorted(radio_names(soup)) == ["inner", "outer", "outer"]

    def test_a_dynamic_component_provides_too(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-component is="tabs" name="dyn"><c-tabs.tab text="A">a</c-tabs.tab></c-component>')
        assert radio_names(soup) == ["dyn"]

    def test_a_tab_marked_only_still_takes_the_name(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-tabs name="s"><c-tabs.tab text="A" only>a</c-tabs.tab></c-tabs>')
        assert radio_names(soup) == ["s"]

    @override_settings(COTTON_ENABLE_CONTEXT_ISOLATION=True)
    def test_works_with_context_isolation(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-tabs name="s"><c-tabs.tab text="A">a</c-tabs.tab></c-tabs>')
        assert radio_names(soup) == ["s"]


class TestWrappers:
    def test_a_project_component_that_provides_tabs_stands_in_for_tabs(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-probe.site_tabs name="site"><c-tabs.tab text="A">a</c-tabs.tab></c-probe.site_tabs>')
        assert radio_names(soup) == ["site"]

    def test_a_wrapper_that_does_not_provide_is_not_a_tabs(self, cotton_render_string_soup):
        # The tab renders in the wrapper's slot, before the wrapper's template
        # puts a <c-tabs> round it, so no tabs is above it yet.
        soup = cotton_render_string_soup('<c-probe.plain_tabs name="site"><c-tabs.tab text="A" /></c-probe.plain_tabs>')
        assert not radio_names(soup)


class TestDrawerAndMegamenu:
    def test_a_button_inside_the_drawer_opens_it(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-drawer id="nav"><c-drawer.button>Open</c-drawer.button></c-drawer>')
        assert soup.find("label", class_="drawer-button")["for"] == "nav"

    def test_an_unrelated_id_in_between_is_ignored(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-drawer id="nav"><c-card id="profile"><c-drawer.button>Open</c-drawer.button></c-card></c-drawer>'
        )
        assert soup.find("label", class_="drawer-button")["for"] == "nav"

    def test_megamenu_items_take_the_megamenu_id(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-megamenu id="site" aria-label="Main"><c-megamenu.item key="a" text="A">x</c-megamenu.item></c-megamenu>'
        )
        assert soup.find("button", popovertarget="site-a") is not None


class TestDefaults:
    def test_a_generated_default_is_generated_once(self, cotton_render_string_soup):
        soup = cotton_render_string_soup("<c-probe.group><c-probe.member /><c-probe.member /></c-probe.group>")
        group = soup.find(attrs={"data-group": True})["data-group"]
        members = [i["data-member"] for i in soup.find_all("i")]
        assert group.startswith("g-")
        # two in the slot, one from the group's own template
        assert members == [group, group, group]


class TestWholeObject:
    def test_the_as_form_gives_every_provided_prop(self, cotton_render_string_soup):
        b = cotton_render_string_soup('<c-tabs name="s"><c-probe.whole /></c-tabs>').b
        assert (b["data-found"], b["data-name"]) == ("yes", "s")

    def test_it_is_falsy_with_no_provider(self, cotton_render_string_soup):
        b = cotton_render_string_soup("<c-probe.whole />").b
        assert (b["data-found"], b["data-name"]) == ("no", "")


def test_asking_for_a_prop_that_is_not_provided_fails_loudly(cotton_render_string):
    with pytest.raises(InjectError, match="provides 'tabs' with name, not 'size'"):
        cotton_render_string('<c-tabs size="sm"><c-probe.bad /></c-tabs>')
