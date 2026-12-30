"""The conventions every component follows (FS-001, ``specs/001-conventions/spec.md``).

Each test names the story and scenario it guards. The keyboard walk of US-15
needs a browser and is not covered here.
"""

import re
from html.parser import HTMLParser
from importlib.metadata import requires
from pathlib import Path

import pytest
from django.template import base as template_base
from django.test import override_settings

import daisy_cotton

COTTON_DIR = Path(next(iter(daisy_cotton.__path__))).resolve() / "templates" / "cotton"


class TestPackageDependencies:
    def test_the_package_depends_on_django_and_django_cotton_only(self):
        """FS-001 US-2, scenario 1."""
        names = {
            re.split(r"[\s<>=!~;\[(]", line, maxsplit=1)[0].lower()
            for line in (requires("daisy-cotton") or [])
        }

        assert names == {"django", "django-cotton"}


class TestClassOrder:
    def test_callers_classes_follow_the_base_class_and_precede_the_modifiers(
        self, cotton_render_string_soup
    ):
        """FS-001 US-5, scenario 1."""
        badge = cotton_render_string_soup(
            '<c-badge variant="primary" class="ml-2" />'
        ).span
        button = cotton_render_string_soup(
            '<c-button size="sm" class="w-full" />'
        ).button

        assert badge["class"] == ["badge", "ml-2", "badge-primary"]
        assert button["class"] == ["btn", "w-full", "btn-sm"]

    @pytest.mark.parametrize(
        ("source", "expected"),
        [("<c-hero />", 'class="hero"'), ('<c-stat title="a" />', 'class="stat"')],
    )
    def test_a_component_given_no_class_writes_no_trailing_space(
        self, cotton_render_string, source, expected
    ):
        """FS-001 US-5, scenario 2, read from the raw string."""
        assert expected in cotton_render_string(source)


class TestProjectOverride:
    MARKER = '<i data-overridden="icon"></i>'

    @pytest.fixture
    def project_templates(self, tmp_path, settings):
        components = tmp_path / "cotton"
        components.mkdir()
        (components / "icon.html").write_text(self.MARKER)
        (components / "modal.html").write_text(
            '<dialog data-overridden="modal"></dialog>'
        )
        templates = [{**settings.TEMPLATES[0], "DIRS": [tmp_path]}]
        with override_settings(TEMPLATES=templates):
            yield

    @pytest.mark.parametrize(
        "source",
        [
            "<c-icon />",
            '<c-button icon="x" />',
            '<c-alert icon="x">a</c-alert>',
            '<c-menu.item icon="x" />',
            '<c-dock.item icon="x" label="a" />',
        ],
    )
    def test_a_project_icon_template_is_drawn_by_every_component_that_draws_an_icon(
        self, project_templates, cotton_render_string, source
    ):
        """FS-001 US-9, scenario 1."""
        assert self.MARKER in cotton_render_string(source)

    def test_a_project_template_at_a_components_path_replaces_it(
        self, project_templates, cotton_render_string
    ):
        """FS-001 US-9, scenario 3."""
        assert 'data-overridden="modal"' in cotton_render_string("<c-modal>a</c-modal>")


class TestNavigationLandmarksAreTranslated:
    @pytest.mark.parametrize(
        ("source", "message"),
        [
            ("<c-breadcrumbs>x</c-breadcrumbs>", "Breadcrumbs"),
            ("<c-dock>x</c-dock>", "Dock"),
            ('<c-megamenu id="m">x</c-megamenu>', "Site"),
            ("<c-navbar>x</c-navbar>", "Main"),
        ],
    )
    def test_the_landmarks_name_reaches_its_aria_label_through_gettext(
        self, cotton_render_string_soup, monkeypatch, source, message
    ):
        """FS-001 US-16, scenario 1."""
        monkeypatch.setattr(
            template_base, "gettext_lazy", lambda text: f"[t]{text}[/t]"
        )

        soup = cotton_render_string_soup(source)

        assert soup.nav["aria-label"] == f"[t]{message}[/t]"

    def test_the_megamenus_menu_button_is_translated(
        self, cotton_render_string, monkeypatch
    ):
        monkeypatch.setattr(
            template_base, "gettext_lazy", lambda text: f"[t]{text}[/t]"
        )

        assert "[t]Menu[/t]" in cotton_render_string(
            '<c-megamenu id="m">x</c-megamenu>'
        )


TAG = re.compile(r"\{%.*?%\}|\{\{.*?\}\}|\{#.*?#\}", re.DOTALL)
DYNAMIC_ELEMENT = re.compile(r"<(/?)\{\{.*?\}\}")
BLOCKTRANS = re.compile(
    r"\{%\s*blocktrans(?:late)?\b.*?\{%\s*endblocktrans(?:late)?\s*%\}", re.DOTALL
)
COMMENT_BLOCK = re.compile(r"\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}", re.DOTALL)
WORD = re.compile(r"[^\W\d_]{2,}")
WORDED_ATTRIBUTES = {
    "aria-label",
    "aria-roledescription",
    "title",
    "alt",
    "placeholder",
}


class LiteralWords(HTMLParser):
    """Collect every literal word in text nodes and in the worded attributes."""

    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        if tag == "c-vars":
            return
        for name, value in attrs:
            if name in WORDED_ATTRIBUTES and value and WORD.search(value):
                self.found.append(f'{name}="{value}"')

    def handle_data(self, data):
        if WORD.search(data):
            self.found.append(data.strip())


def literal_words(source):
    """The words a template writes outside ``{% trans %}`` and ``{% blocktrans %}``."""
    source = BLOCKTRANS.sub("", COMMENT_BLOCK.sub("", source))
    parser = LiteralWords()
    # An element named by a variable, such as <{{ element }}>, still opens a tag.
    parser.feed(TAG.sub("", DYNAMIC_ELEMENT.sub(r"<\1x", source)))
    return parser.found


class TestNoUntranslatedWords:
    def test_no_component_template_writes_a_word_outside_a_translation(self):
        """FS-001 US-16, scenario 2."""
        offenders = {
            path.relative_to(COTTON_DIR).as_posix(): found
            for path in sorted(COTTON_DIR.rglob("*.html"))
            if (found := literal_words(path.read_text()))
        }

        assert not offenders

    def test_the_check_sees_a_word_in_text_and_in_an_aria_label(self):
        assert literal_words('<nav aria-label="Main">Home</nav>') == [
            'aria-label="Main"',
            "Home",
        ]

    def test_the_check_ignores_a_translated_string(self):
        assert not literal_words('<nav aria-label="{% trans "Main" %}"></nav>')

    def test_the_check_ignores_a_translated_block(self):
        source = "<p>{% blocktrans %}Hello {{ name }}{% endblocktrans %}</p>"

        assert not literal_words(source)
