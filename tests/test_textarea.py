"""Tests for <c-form.textarea>: daisyUI's multi-line text box.

Sources render through the Cotton compiler as a caller's template would, so
attributes and the default slot reach the component the way they do in a real
page.
"""


class TestTextarea:
    def test_slot_becomes_the_value_with_nothing_added_around_it(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.textarea name="bio" rows="3" variant="secondary" size="sm">'
            "Hello"
            "</c-form.textarea>"
        )

        textareas = soup.find_all("textarea")
        assert len(textareas) == 1
        textarea = textareas[0]
        for token in ("textarea", "textarea-secondary", "textarea-sm"):
            assert token in textarea["class"]
        assert textarea["name"] == "bio"
        assert textarea["rows"] == "3"
        assert textarea.get_text() == "Hello"
        assert soup.find("label") is None

    def test_ghost_adds_the_ghost_class(self, cotton_render_string_soup):
        soup = cotton_render_string_soup("<c-form.textarea ghost>Hi</c-form.textarea>")

        assert "textarea-ghost" in soup.find("textarea")["class"]

    def test_variant_error_and_aria_invalid_carry_through(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.textarea variant="error" aria-invalid="true" />'
        )

        textarea = soup.find("textarea")
        assert "textarea-error" in textarea["class"]
        assert textarea["aria-invalid"] == "true"

    def test_an_unknown_variant_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.textarea variant="rainbow" />')

        assert "textarea-rainbow" not in soup.find("textarea")["class"]

    def test_an_unknown_size_emits_no_class_and_does_not_raise(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup('<c-form.textarea size="xxl" />')

        assert "textarea-xxl" not in soup.find("textarea")["class"]

    def test_class_merges_with_the_modifier_classes(self, cotton_render_string_soup):
        soup = cotton_render_string_soup('<c-form.textarea class="join-item" />')

        assert "join-item" in soup.find("textarea")["class"]


class TestTextareaDescribedByFieldset:
    """The control points at the enclosing fieldset's description and errors."""

    def _control(self, soup):
        return soup.find("textarea")

    def test_described_by_description_and_errors(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            "<c-form.textarea></c-form.textarea></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description f-errors"

    def test_description_alone_gives_its_id_alone(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" description="Help"><c-form.textarea>'
            "</c-form.textarea></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_fieldset_without_an_id_gives_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset description="Help"><c-form.textarea></c-form.textarea>'
            "</c-form.fieldset>"
        )

        assert not self._control(soup).has_attr("aria-describedby")

    def test_its_own_aria_describedby_wins(self, cotton_render_string):
        html = cotton_render_string(
            '<c-form.fieldset id="f" description="Help" errors="Bad">'
            '<c-form.textarea aria-describedby="mine"></c-form.textarea>'
            "</c-form.fieldset>"
        )

        assert html.count("aria-describedby=") == 1
        assert 'aria-describedby="mine"' in html

    def test_description_slot_before_the_control_is_referenced(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f"><c-slot name="description">Help</c-slot>'
            "<c-form.textarea></c-form.textarea></c-form.fieldset>"
        )

        assert self._control(soup)["aria-describedby"] == "f-description"

    def test_errors_as_a_list_are_referenced(self, cotton_render_string_soup):
        soup = cotton_render_string_soup(
            '<c-form.fieldset id="f" :errors="errors"><c-form.textarea>'
            "</c-form.textarea></c-form.fieldset>",
            {"errors": ["One", "Two"]},
        )

        assert self._control(soup)["aria-describedby"] == "f-errors"

    def test_without_a_fieldset_it_renders_no_aria_describedby(
        self, cotton_render_string_soup
    ):
        soup = cotton_render_string_soup("<c-form.textarea></c-form.textarea>")

        assert not self._control(soup).has_attr("aria-describedby")
