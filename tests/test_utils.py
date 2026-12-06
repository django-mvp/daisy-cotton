"""Tests for sharing a container's props with the components inside it.

The mechanism is ``daisy_cotton.utils``. The containers and readers are the
components in ``tests/fixtures/shared_props``, rendered
through the Cotton compiler as a host project's templates would be.
"""

import re
from pathlib import Path

import pytest
from django.core.exceptions import ImproperlyConfigured
from django.template import Context, engines
from django.test import override_settings

from daisy_cotton.utils import ComponentStack, InjectError, Provided

C = "shared_props"


def radio_names(soup):
    return [i.get("name") for i in soup.find_all("input", type="radio")]


class TestNearestProvider:
    def test_a_reader_takes_the_value_the_container_was_given(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.container name="n1"><c-{C}.reader /></c-{C}.container>'
        )
        assert soup.find("b")["data-name"] == "n1"

    def test_the_nearest_container_wins_across_nesting(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            f'<c-{C}.container name="outer"><c-{C}.container name="inner">'
            f"<c-{C}.reader />"
            f"</c-{C}.container><c-{C}.reader /></c-{C}.container>"
        )
        assert [b["data-name"] for b in soup.find_all("b")] == ["inner", "outer"]

    def test_a_component_in_between_is_ignored_even_with_a_same_named_prop(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.container name="outer"><c-{C}.unrelated name="decoy">'
            f"<c-{C}.reader /></c-{C}.unrelated></c-{C}.container>"
        )
        assert soup.find("b")["data-name"] == "outer"

    def test_an_empty_string_attribute_stays_empty(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            f'<c-{C}.container id=""><c-{C}.reader /></c-{C}.container>'
        )
        assert soup.find("b")["data-id"] == ""


class TestTypes:
    def test_a_dynamic_attribute_arrives_typed_through_the_as_form(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.other_group :items="items"><c-{C}.typed_reader />'
            f"</c-{C}.other_group>",
            {"items": [1, 2, 3]},
        )
        assert soup.find("b")["data-type"] == "3"

    def test_a_dynamic_attribute_arrives_as_text_through_a_vars_default(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.container :name="prefix"><c-{C}.reader /></c-{C}.container>',
            {"prefix": 42},
        )
        assert soup.find("b")["data-name"] == "42"


class TestGeneratedDefaults:
    def test_slot_readers_and_the_own_template_reader_get_one_value(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f"<c-{C}.container><c-{C}.reader /><c-{C}.reader /></c-{C}.container>"
        )
        container = soup.find("div")["id"]
        assert container.startswith("g-")
        assert [b["data-id"] for b in soup.find_all("b")] == [container, container]
        assert soup.find("i")["data-own-id"] == container

    @pytest.mark.parametrize("isolation", [False, True], ids=["shared", "isolated"])
    def test_an_own_template_reader_alone_gets_the_containers_value(
        self, cotton_render_string_soup, isolation
    ):
        # Nothing in the slot reads first, so the value can only come from what
        # the container recorded while its own template rendered.
        with override_settings(COTTON_ENABLE_CONTEXT_ISOLATION=isolation):
            soup = cotton_render_string_soup(f"<c-{C}.container />")
        assert soup.find("i")["data-own-id"] == soup.find("div")["id"]

    def test_a_page_class_on_the_container_is_not_repeated_after_many_reads(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.container class="page"><c-{C}.reader /><c-{C}.reader />'
            f"<c-{C}.reader /></c-{C}.container>"
        )
        assert soup.find("div")["class"] == ["box", "page"]

    def test_a_named_slot_written_after_a_reader_still_replaces_the_worked_out_value(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.container><c-{C}.reader /><c-slot name="id">late</c-slot>'
            f"</c-{C}.container>"
        )
        assert soup.find("div")["id"] == "late"

    def test_a_named_slot_already_rendered_counts_as_the_containers_value(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.container><c-slot name="id">early</c-slot><c-{C}.reader />'
            f"</c-{C}.container>"
        )
        assert soup.find("b")["data-id"] == "early"


class TestRenderingModes:
    def test_a_reader_marked_only_still_reads(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            f'<c-{C}.container name="s"><c-{C}.reader only /></c-{C}.container>'
        )
        assert soup.find("b")["data-name"] == "s"

    @override_settings(COTTON_ENABLE_CONTEXT_ISOLATION=True)
    def test_context_isolation(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            f'<c-{C}.container name="s"><c-{C}.reader /></c-{C}.container>'
        )
        assert soup.find("b")["data-name"] == "s"
        assert soup.find("i")["data-own-name"] == "s"

    def test_a_container_rendered_by_name(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            f'<c-component is="{C}.container" name="dyn"><c-{C}.reader /></c-component>'
        )
        assert soup.find("b")["data-name"] == "dyn"

    def test_the_cotton_tag_syntax(self, cotton_render_string):
        html = cotton_render_string(
            f'{{% cotton {C}.container name="tag" %}}'
            f"{{% cotton {C}.reader / %}}{{% endcotton %}}"
        )
        assert 'data-name="tag"' in html


class TestWholeObject:
    def test_the_as_form_reads_each_prop_by_name(self, cotton_render_string_soup):
        b = cotton_render_string_soup(
            f'<c-{C}.container name="s"><c-{C}.whole_reader /></c-{C}.container>'
        ).b
        assert (b["data-found"], b["data-name"]) == ("yes", "s")

    def test_no_provider_gives_an_empty_value_and_a_false_object(
        self, cotton_render_string_soup
    ):
        reader = cotton_render_string_soup(f"<c-{C}.whole_reader />").b
        single = cotton_render_string_soup(f"<c-{C}.reader />").b
        assert (reader["data-found"], reader["data-name"], reader["data-encloses"]) == (
            "no",
            "",
            "False",
        )
        assert single["data-name"] == ""

    def test_encloses_is_true_only_for_the_nearest_enclosing_component(
        self, cotton_render_string_soup
    ):
        near = cotton_render_string_soup(
            f"<c-{C}.container><c-{C}.whole_reader /></c-{C}.container>"
        ).b
        far = cotton_render_string_soup(
            f"<c-{C}.container><c-{C}.unrelated><c-{C}.whole_reader />"
            f"</c-{C}.unrelated></c-{C}.container>"
        ).b
        assert (near["data-encloses"], far["data-encloses"]) == ("True", "False")


class TestErrors:
    @pytest.mark.parametrize("debug", [False, True], ids=["debug-off", "debug-on"])
    def test_a_prop_not_shared_raises_naming_container_name_and_props(
        self, cotton_render_string, monkeypatch, debug
    ):
        # Template debug mode is on in any project with DEBUG = True. Django then
        # annotates the error with the template it came from, which a <c-vars>
        # default cannot provide; the error must still reach the developer.
        monkeypatch.setattr(engines["django"].engine, "debug", debug)
        with pytest.raises(
            InjectError,
            match=r"<c-shared_props.container> shares 'group' with name, id, class, "
            r"not 'size'",
        ):
            cotton_render_string(
                f"<c-{C}.container><c-{C}.bad_reader /></c-{C}.container>"
            )

    def test_a_malformed_stack_entry_raises_improperly_configured(self):
        context = Context({"cotton_data": {"stack": [{"key": "x"}]}})
        with pytest.raises(ImproperlyConfigured, match="django-cotton"):
            ComponentStack(context)

    def test_no_stack_finds_nothing(self):
        found = ComponentStack(Context({})).find("group")
        assert isinstance(found, Provided) and not found


class TestTabsWrappers:
    def test_a_wrapper_that_shares_tabs_name_gives_its_tabs_that_name(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.site_tabs name="site"><c-tabs.tab text="A">a</c-tabs.tab>'
            f"</c-{C}.site_tabs>"
        )
        assert radio_names(soup) == ["site"]

    def test_a_wrapper_that_shares_nothing_leaves_button_tabs(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            f'<c-{C}.plain_tabs name="site"><c-tabs.tab text="A" /></c-{C}.plain_tabs>'
        )
        assert not radio_names(soup) and soup.find("button") is not None


class TestTabs:
    def test_every_tab_is_a_radio_named_by_the_tabs_and_the_tabs_element_has_no_name(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-tabs name="settings"><c-tabs.tab text="A">a</c-tabs.tab>'
            '<c-tabs.tab text="B">b</c-tabs.tab></c-tabs>'
        )
        assert radio_names(soup) == ["settings", "settings"]
        assert soup.find(role="tablist").get("name") is None

    def test_a_tab_keeps_its_own_name(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-tabs name="s"><c-tabs.tab name="o" text="A">a</c-tabs.tab></c-tabs>'
        )
        assert radio_names(soup) == ["o"]

    def test_tabs_without_a_name_are_button_tabs(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-tabs><c-tabs.tab text="A" /></c-tabs>')
        assert soup.find("button") is not None and not radio_names(soup)


ROOT = Path(__file__).resolve().parent.parent
COMPONENTS = ROOT / "tests/fixtures/shared_props/templates/cotton/stepper"
SECTION = "## Sharing a container's props"


def readme_section() -> str:
    text = (ROOT / "README.md").read_text()
    start = text.index(SECTION)
    end = text.index("\n## ", start + 1)
    return text[start:end]


def code_blocks(section: str) -> list[str]:
    return re.findall(r"```django\n(.*?)```", section, flags=re.S)


class TestReadmeExample:
    def test_the_documented_container_and_inner_component_are_the_ones_rendered(self):
        blocks = code_blocks(readme_section())
        assert (COMPONENTS / "index.html").read_text() in blocks
        assert (COMPONENTS / "step.html").read_text() in blocks

    def test_the_example_renders_as_documented(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-stepper id="signup"><c-stepper.step text="Account" />'
            '<c-stepper.step text="Plan" /></c-stepper>'
        )
        assert soup.find("ol")["id"] == "signup"
        assert [li["data-stepper"] for li in soup.find_all("li")] == [
            "signup",
            "signup",
        ]

    def test_the_example_generates_one_id_when_the_page_gives_none(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-stepper><c-stepper.step text="Account" /></c-stepper>'
        )
        assert soup.find("li")["data-stepper"] == soup.find("ol")["id"] != ""

    def test_a_reader_missing_the_first_line_load_prints_the_tag_as_text(
        self, cotton_render_string
    ):
        html = cotton_render_string(
            '<c-stepper id="x"><c-shared_props.no_load_reader /></c-stepper>'
        )
        assert "{% inject" in html

    def test_the_section_states_the_first_line_rule_and_the_error_if_missed(
        self,
    ):
        section = readme_section()
        assert "first line" in section
        assert "prints the tag" in section

    def test_the_section_has_a_row_for_tabs(self):
        assert "`tabs`" in readme_section()


class TestDjangoCottonCap:
    def test_django_cotton_is_capped_below_the_next_major(self):
        pyproject = (ROOT / "pyproject.toml").read_text()
        assert '"django-cotton>=2.9,<3"' in pyproject
