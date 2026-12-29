"""Every name a component declares in ``<c-vars>`` must be read by its own template.

A declared name that the template never reads is worse than an undocumented
one. Cotton strips declared names out of the attribute pass-through, so setting
it does nothing *and* it never reaches the DOM either — there is no error, no
warning, and nothing in the rendered page to tell the caller it was ignored.

"Read" means read as a template expression: ``{{ name }}``, a ``{% %}`` tag that
names it, or a dynamic attribute such as ``:title="name"``. A literal HTML
attribute that merely contains the word does not count — ``data-prefix="$"``
alongside a declared ``prefix`` is exactly the shape this guard exists to catch.

Declarations are read out of the template source rather than from a rendered
page: a ghost attribute produces no output at all, so there is nothing in the
DOM to assert against.
"""

import re
from pathlib import Path

import pytest

import daisy_cotton

COTTON_DIR = Path(next(iter(daisy_cotton.__path__))).resolve() / "templates" / "cotton"

CVARS = re.compile(r"<c-vars\b(?P<body>.*?)/?>", re.DOTALL)

# An attribute value is a quoted string, which may itself contain a quoted
# `{% trans "..." %}` default, or a bare token such as `False`. `class:merge`
# declares `class`: the suffix tells Cotton to merge the caller's classes in.
VALUE = r"""(?:"(?:\{%.*?%\}|[^"])*"|'(?:\{%.*?%\}|[^'])*'|[^\s"'<>=]+)"""
DECLARATION = re.compile(
    rf"(?P<name>:?[A-Za-z_][\w-]*)(?::merge)?(?:\s*=\s*(?:{VALUE}))?", re.DOTALL
)

EXPRESSION = re.compile(r"\{\{.*?\}\}|\{%.*?%\}", re.DOTALL)
DYNAMIC_ATTR = re.compile(r"""(?<![\w:]):[A-Za-z_][\w-]*\s*=\s*"([^"]*)\"""")
COMMENT_BLOCK = re.compile(r"\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}", re.DOTALL)


def declared_names(cvars_body):
    """Every attribute name declared inside a ``<c-vars>`` tag, in order."""
    names = []
    end_of_previous = 0
    for match in DECLARATION.finditer(cvars_body):
        if match.start() < end_of_previous:
            continue
        end_of_previous = match.end()
        names.append(match.group("name").lstrip(":"))
    return names


def expressions(body):
    """Every template expression in a component body, joined into one string.

    Prose inside ``{% comment %}`` is dropped first: a props list in a comment
    block names attributes without reading any of them.
    """
    body = COMMENT_BLOCK.sub("", body)
    return " ".join(EXPRESSION.findall(body) + DYNAMIC_ATTR.findall(body))


def is_read(name, source):
    """Is ``name`` read as a variable anywhere in ``source``?

    Cotton exposes a hyphenated attribute under an underscored name, so
    ``hide-label`` is declared one way and read the other.
    """
    spellings = {name, name.replace("-", "_")}
    return any(re.search(rf"\b{re.escape(s)}\b", source) for s in spellings)


def components_with_declarations():
    """Each packaged component template that declares attributes, by path."""
    found = []
    for path in sorted(COTTON_DIR.rglob("*.html")):
        source = path.read_text()
        if CVARS.search(source):
            found.append(path.relative_to(COTTON_DIR).as_posix())
    return found


COMPONENTS = components_with_declarations()


class TestDeclaredAttributesAreRead:
    def test_inventory_is_nonempty(self):
        assert len(COMPONENTS) > 15, "cotton template discovery looks broken"

    @pytest.mark.parametrize("relpath", COMPONENTS)
    def test_no_declared_attribute_goes_unread(self, relpath):
        source = (COTTON_DIR / relpath).read_text()
        declaration = CVARS.search(source)
        body = source[: declaration.start()] + source[declaration.end() :]

        unread = [
            name
            for name in declared_names(declaration.group("body"))
            if not is_read(name, expressions(body))
        ]

        assert not unread, (
            f"{relpath} declares {', '.join(unread)} and never reads it. "
            "Read it, or drop the declaration so a caller's value reaches the DOM."
        )


# Components whose declaration is the contract an override follows
# (docs/adr/0001-icon-is-an-extension-point.md), so it is left as written.
DECLARES_WITHOUT_DEFAULTS_ON_PURPOSE = {"icon.html"}

def names_without_default(cvars_body):
    """Every name a ``<c-vars>`` tag declares with no ``=`` default."""
    missing = []
    end_of_previous = 0
    for match in DECLARATION.finditer(cvars_body):
        if match.start() < end_of_previous:
            continue
        end_of_previous = match.end()
        if "=" not in match.group(0):
            missing.append(match.group("name").lstrip(":"))
    return missing


class TestEveryDeclaredAttributeHasADefault:
    """A name with no default reads the page's template context (FS-001 US-6)."""

    def test_no_component_declares_a_name_without_a_default(self):
        offenders = {}
        for relpath in COMPONENTS:
            if relpath in DECLARES_WITHOUT_DEFAULTS_ON_PURPOSE:
                continue
            body = CVARS.search((COTTON_DIR / relpath).read_text()).group("body")
            if missing := names_without_default(body):
                offenders[relpath] = missing

        assert not offenders, (
            "These components declare names with no default, so a page "
            f"variable of the same name changes how they render: {offenders}"
        )


# The caller's markup for each component, giving none of its declared names
# beyond what the component needs to draw.
LEAK_CALLERS = {
    "breadcrumbs/index.html": "<c-breadcrumbs>x</c-breadcrumbs>",
    "breadcrumbs/item.html": '<c-breadcrumbs.item text="Home" />',
    "dock/index.html": "<c-dock>x</c-dock>",
    "dock/item.html": '<c-dock.item label="Home" />',
    "footer/nav.html": "<c-footer.nav>x</c-footer.nav>",
    "link.html": '<c-link href="/a" text="Guide" />',
    "megamenu/index.html": '<c-megamenu id="m">x</c-megamenu>',
    "megamenu/item.html": '<c-megamenu.item megamenu="m" key="k" text="T">x</c-megamenu.item>',
    "menu/index.html": "<c-menu>x</c-menu>",
    "menu/item.html": '<c-menu.item href="/a" />',
    "menu/submenu.html": '<c-menu.submenu text="S">x</c-menu.submenu>',
    "menu/title.html": '<c-menu.title text="T" />',
    "menu/divider.html": "<c-menu.divider />",
    "mockup/code/line.html": '<c-mockup.code.line text="x" />',
    "navbar.html": "<c-navbar>x</c-navbar>",
    "steps/index.html": "<c-steps>x</c-steps>",
    "steps/step.html": '<c-steps.step text="Order" />',
    "tabs/index.html": "<c-tabs>x</c-tabs>",
    "tabs/tab.html": '<c-tabs.tab text="One" />',
}


class TestPageContextDoesNotLeakIntoComponents:
    @pytest.mark.parametrize("relpath", sorted(LEAK_CALLERS))
    def test_a_page_variable_named_like_an_attribute_changes_nothing(
        self, relpath, cotton_render_string
    ):
        body = CVARS.search((COTTON_DIR / relpath).read_text()).group("body")
        page = {
            name.replace("-", "_"): "leak" for name in declared_names(body)
        }
        caller = LEAK_CALLERS[relpath]

        assert cotton_render_string(caller, dict(page)) == cotton_render_string(caller)


class TestTheGuardItselfReadsDeclarations:
    def test_a_translated_default_is_one_declaration(self):
        assert declared_names(' label="{% trans "Search" %}" ') == ["label"]

    def test_an_unquoted_default_is_one_declaration(self):
        assert declared_names(" row=False wrap=False ") == ["row", "wrap"]

    def test_a_merged_class_is_one_declaration_of_class(self):
        assert declared_names(' size class:merge="dock" ') == ["size", "class"]

    def test_a_dynamic_declaration_drops_its_colon(self):
        assert declared_names(""" :size_opts="{'sm': 'x'}" """) == ["size_opts"]

    def test_a_literal_attribute_is_not_a_read(self):
        assert not is_read("prefix", expressions('<pre data-prefix="$">'))

    def test_a_variable_is_a_read(self):
        assert is_read("prefix", expressions('<pre data-prefix="{{ prefix }}">'))

    def test_a_dynamic_attribute_is_a_read(self):
        assert is_read("info", expressions('<c-page.info :text="info" />'))

    def test_a_comment_block_is_not_a_read(self):
        assert not is_read(
            "fade", expressions("{% comment %}fade — dims the page{% endcomment %}")
        )
