"""Tests for <c-form.checkbox>: daisyUI's native on-off control.

Sources render through the Cotton compiler as a caller's template would, so
attributes reach the component the way they do in a real page.
"""


class TestCheckbox:
    def test_checked_renders_native_checkbox_with_modifiers(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.checkbox name="terms" variant="primary" size="sm" checked />'
        )

        checkboxes = soup.find_all("input", type="checkbox")
        assert len(checkboxes) == 1
        checkbox = checkboxes[0]
        for token in ("checkbox", "checkbox-primary", "checkbox-sm"):
            assert token in checkbox["class"]
        assert checkbox["name"] == "terms"
        assert checkbox.get("checked") is not None

    def test_disabled_is_native(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.checkbox name="terms" disabled />')

        checkbox = soup.find("input", type="checkbox")
        assert checkbox.get("disabled") is not None

    def test_an_unknown_variant_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.checkbox variant="rainbow" />')

        assert "checkbox-rainbow" not in soup.find("input", type="checkbox")["class"]

    def test_an_unknown_size_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.checkbox size="xxl" />')

        assert "checkbox-xxl" not in soup.find("input", type="checkbox")["class"]

    def test_class_merges_with_the_modifier_classes(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.checkbox class="join-item" />')

        assert "join-item" in soup.find("input", type="checkbox")["class"]


class TestCheckboxDescribedByFieldset:
    """The control points at the enclosing fieldset's description and errors."""

    def _control(self, soup):
        return soup.find("input")

    def test_described_by_description_and_errors(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            "<c-form.checkbox /></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description f-errors"

    def test_description_alone_gives_its_id_alone(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help"><c-form.checkbox />'
            "</c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_fieldset_without_an_id_gives_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset description="Help"><c-form.checkbox /></c-form.fieldset>'
        )

        assert not self._control(soup).has_attr("aria-describedby")

    def test_its_own_aria_describedby_wins(self, cotton_render_string):
        html = cotton_render_string(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            '<c-form.checkbox aria-describedby="mine" /></c-form.fieldset>'
        )

        assert html.count("aria-describedby=") == 1
        assert 'aria-describedby="mine"' in html

    def test_description_slot_before_the_control_is_referenced(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f"><c-slot name="description">Help</c-slot>'
            "<c-form.checkbox /></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_errors_as_a_list_are_referenced(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" :errors="errors"><c-form.checkbox />'
            "</c-form.fieldset>",
            {"errors": ["One", "Two"]},
        )

        assert self._control(soup)["aria-describedby"] == "f-errors"

    def test_without_a_fieldset_it_renders_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup("<c-form.checkbox />")

        assert not self._control(soup).has_attr("aria-describedby")


class TestCheckboxIgnoresFieldsetName:
    def test_checkboxes_take_no_name(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset name="plan"><c-form.checkbox /><c-form.checkbox />'
            "</c-form.fieldset>"
        )

        assert not any(c.has_attr("name") for c in soup.find_all("input"))
