"""Tests for <c-form.radio>: daisyUI's native one-of-many control.

Sources render through the Cotton compiler as a caller's template would, so
attributes reach the component the way they do in a real page.
"""


class TestRadio:
    def test_name_value_and_variant_render_native_radio(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.radio name="shipping" value="standard" variant="accent" />'
        )

        radios = soup.find_all("input", type="radio")
        assert len(radios) == 1
        radio = radios[0]
        assert "radio" in radio["class"]
        assert "radio-accent" in radio["class"]
        assert radio["name"] == "shipping"
        assert radio["value"] == "standard"

    def test_disabled_is_native(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.radio name="shipping" disabled />')

        radio = soup.find("input", type="radio")
        assert radio.get("disabled") is not None

    def test_an_unknown_variant_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.radio variant="rainbow" />')

        assert "radio-rainbow" not in soup.find("input", type="radio")["class"]

    def test_an_unknown_size_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.radio size="xxl" />')

        assert "radio-xxl" not in soup.find("input", type="radio")["class"]

    def test_class_merges_with_the_modifier_classes(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.radio class="join-item" />')

        assert "join-item" in soup.find("input", type="radio")["class"]


class TestRadioDescribedByFieldset:
    """The control points at the enclosing fieldset's description and errors."""

    def _control(self, soup):
        return soup.find("input")

    def test_described_by_description_and_errors(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help" errors="Bad"><c-form.radio />'
            "</c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description f-errors"

    def test_description_alone_gives_its_id_alone(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help"><c-form.radio />'
            "</c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_fieldset_without_an_id_gives_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset description="Help"><c-form.radio /></c-form.fieldset>'
        )

        assert not self._control(soup).has_attr("aria-describedby")

    def test_its_own_aria_describedby_wins(self, cotton_render_string):
        html = cotton_render_string(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            '<c-form.radio aria-describedby="mine" /></c-form.fieldset>'
        )

        assert html.count("aria-describedby=") == 1
        assert 'aria-describedby="mine"' in html

    def test_description_slot_before_the_control_is_referenced(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f"><c-slot name="description">Help</c-slot>'
            "<c-form.radio /></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_errors_as_a_list_are_referenced(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" :errors="errors"><c-form.radio />'
            "</c-form.fieldset>",
            {"errors": ["One", "Two"]},
        )

        assert self._control(soup)["aria-describedby"] == "f-errors"

    def test_without_a_fieldset_it_renders_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup("<c-form.radio />")

        assert not self._control(soup).has_attr("aria-describedby")


class TestRadioTakesFieldsetName:
    def test_radios_without_a_name_take_the_fieldsets(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset name="plan"><c-form.radio value="a" />'
            '<c-form.radio value="b" /><c-form.radio value="c" /></c-form.fieldset>'
        )

        assert [r["name"] for r in soup.find_all("input")] == ["plan"] * 3
        assert soup.find("fieldset")["name"] == "plan"

    def test_a_name_on_the_radio_wins(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset name="plan"><c-form.radio name="own" /></c-form.fieldset>'
        )

        assert soup.find("input")["name"] == "own"

    def test_without_a_fieldset_name_the_radio_has_none(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            "<c-form.fieldset><c-form.radio /></c-form.fieldset><c-form.radio />"
        )

        assert not any(r.has_attr("name") for r in soup.find_all("input"))
