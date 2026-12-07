"""Tests for <c-form.toggle>: daisyUI's switch, rendered as a checkbox.

Sources render through the Cotton compiler as a caller's template would, so
attributes reach the component the way they do in a real page.
"""


class TestToggle:
    def test_name_and_size_render_native_switch(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.toggle name="dark_mode" size="lg" variant="primary" />'
        )

        toggles = soup.find_all("input", attrs={"role": "switch"})
        assert len(toggles) == 1
        toggle = toggles[0]
        assert toggle["type"] == "checkbox"
        assert "toggle" in toggle["class"]
        assert "toggle-lg" in toggle["class"]
        assert "toggle-primary" in toggle["class"]
        assert toggle["name"] == "dark_mode"

    def test_disabled_is_native(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.toggle name="dark_mode" disabled />')

        toggle = soup.find("input", attrs={"role": "switch"})
        assert toggle.get("disabled") is not None

    def test_an_unknown_variant_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.toggle variant="rainbow" />')

        assert (
            "toggle-rainbow"
            not in soup.find("input", attrs={"role": "switch"})["class"]
        )

    def test_an_unknown_size_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.toggle size="xxl" />')

        assert "toggle-xxl" not in soup.find("input", attrs={"role": "switch"})["class"]

    def test_class_merges_with_the_modifier_classes(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.toggle class="join-item" />')

        assert "join-item" in soup.find("input", attrs={"role": "switch"})["class"]


class TestToggleDescribedByFieldset:
    """The control points at the enclosing fieldset's description and errors."""

    def _control(self, soup):
        return soup.find("input")

    def test_described_by_description_and_errors(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            "<c-form.toggle /></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description f-errors"

    def test_description_alone_gives_its_id_alone(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help"><c-form.toggle />'
            "</c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_fieldset_without_an_id_gives_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset description="Help"><c-form.toggle /></c-form.fieldset>'
        )

        assert not self._control(soup).has_attr("aria-describedby")

    def test_its_own_aria_describedby_wins(self, cotton_render_string):
        html = cotton_render_string(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            '<c-form.toggle aria-describedby="mine" /></c-form.fieldset>'
        )

        assert html.count("aria-describedby=") == 1
        assert 'aria-describedby="mine"' in html

    def test_description_slot_before_the_control_is_referenced(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f"><c-slot name="description">Help</c-slot>'
            "<c-form.toggle /></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_errors_as_a_list_are_referenced(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" :errors="errors"><c-form.toggle />'
            "</c-form.fieldset>",
            {"errors": ["One", "Two"]},
        )

        assert self._control(soup)["aria-describedby"] == "f-errors"

    def test_without_a_fieldset_it_renders_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup("<c-form.toggle />")

        assert not self._control(soup).has_attr("aria-describedby")
