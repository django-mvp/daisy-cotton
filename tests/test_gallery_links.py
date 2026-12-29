"""Every link the gallery sidebar renders opens its component's page.

Every sidebar link must open its page, folder components (``<name>/index.html``)
included (FS-009 US-3, ``specs/009-component-gallery/spec.md``). Cases come from
the sidebar itself, collected once from the rendered gallery index, so a
component added later is covered without editing this file.
"""

import pytest
from bs4 import BeautifulSoup
from django.test import Client
from django.urls import reverse


def collect_sidebar_links() -> list[tuple[str, str]]:
    """(component_path, href) for every component link the sidebar renders.

    Collected from the rendered gallery index rather than the catalog
    scanner directly, so this test exercises what a visitor actually gets:
    a link the sidebar never renders can't be covered here, and a link it
    does render is checked against the page it actually points to.
    """
    client = Client()
    response = client.get(reverse("django_cotton_gallery:index"))
    soup = BeautifulSoup(response.content.decode(), "html.parser")
    links = []
    prefix = "/django-cotton-gallery/"
    for anchor in soup.select("a[data-cg-component]"):
        href = anchor["href"]
        assert href.startswith(prefix) and href.endswith("/")
        component_path = href[len(prefix) : -1]
        links.append((component_path, href))
    return links


SIDEBAR_LINKS = collect_sidebar_links()


class TestGallerySidebarLinks:
    def test_sidebar_renders_at_least_one_component_link(self) -> None:
        # An empty collection would make every parametrized case below
        # vacuously "pass" by never running — that must fail loudly instead.
        assert SIDEBAR_LINKS, "the gallery sidebar rendered no component links"

    @pytest.mark.parametrize(
        "component_path,href", SIDEBAR_LINKS, ids=[path for path, _ in SIDEBAR_LINKS]
    )
    def test_sidebar_link_opens_its_component(self, component_path, href) -> None:
        response = Client().get(href)
        assert response.status_code == 200
        name = component_path.rsplit("/", 1)[-1]
        assert f'<h1 class="cg-detail__title">{name}</h1>' in response.content.decode()
