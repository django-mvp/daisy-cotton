"""The demo project is the component gallery alone.

Only what the server renders is asserted here: the gallery's routing, the
raw preview page's assets and the list of themes the picker offers. Nothing
tests, because each needs a browser, the picker's switching, its persistence
across pages and its absence inside frames (FS-009 US-2); that the interface
page does not load the preview assets (US-4, scenario 2); or that a
dismissible alert's button removes it and an icon class draws a glyph inside a
preview (US-4, scenarios 3 and 4).
"""

import importlib
import re

import pytest
from django.test import Client
from django.urls import clear_url_caches, reverse

import demo.urls
from demo import settings as demo_settings


class TestRootRedirectsToGallery:
    def test_root_redirects_to_gallery_index(self, client: Client) -> None:
        response = client.get("/")
        assert response.status_code == 302
        assert response.url == reverse("django_cotton_gallery:index")


class TestPreviewAssetsScopedToRawPage:
    def test_raw_page_includes_the_head_partial_script(self, client: Client) -> None:
        response = client.get(
            reverse("django_cotton_gallery:component_raw", args=["button"])
        )
        assert response.status_code == 200
        html = response.content.decode()
        # daisyUI's CDN files are stylesheets served with `nosniff`, so a
        # browser refuses them as scripts: they must arrive as <link> tags.
        assert (
            '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/daisyui@5">'
            in html
        )
        assert (
            '<link rel="stylesheet" '
            'href="https://cdn.jsdelivr.net/npm/daisyui@5/themes.css">' in html
        )
        assert '<script src="https://cdn.jsdelivr.net/npm/daisyui' not in html
        assert "cdn.jsdelivr.net/npm/@tailwindcss/browser@4" in html
        assert "cdn.jsdelivr.net/npm/alpinejs@3" in html
        # An icon font, so a class such as `bi bi-house` typed into an icon
        # attribute in the gallery renders a real glyph.
        assert (
            '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/'
            'bootstrap-icons@1/font/bootstrap-icons.min.css">' in html
        )
        # The theme bootstrap runs before paint so a saved theme applies
        # without a flash of the default theme.
        assert "data-theme" in html

    def test_raw_page_loads_alpines_browser_build(self, client: Client) -> None:
        response = client.get(
            reverse("django_cotton_gallery:component_raw", args=["button"])
        )
        html = response.content.decode()
        # The bare package URL resolves to Alpine's CommonJS build, which throws
        # "module is not defined" in a browser, so no Alpine attribute works.
        assert "cdn.jsdelivr.net/npm/alpinejs@3/dist/cdn.min.js" in html


class TestGalleryHasNoExtraCssOrJs:
    def test_no_extra_css_configured(self) -> None:
        assert not getattr(demo_settings, "DJANGO_COTTON_GALLERY_EXTRA_CSS", ())

    def test_no_extra_js_configured(self) -> None:
        assert not getattr(demo_settings, "DJANGO_COTTON_GALLERY_EXTRA_JS", ())


class TestNoHostPackageInstalled:
    def test_flex_menu_not_installed(self) -> None:
        assert "flex_menu" not in demo_settings.INSTALLED_APPS

    def test_easy_icons_not_installed(self) -> None:
        assert "easy_icons" not in demo_settings.INSTALLED_APPS

    def test_crispy_forms_not_installed(self) -> None:
        assert "crispy_forms" not in demo_settings.INSTALLED_APPS

    def test_crispy_tailwind_not_installed(self) -> None:
        assert "crispy_tailwind" not in demo_settings.INSTALLED_APPS


class TestGalleryRoutedOnlyWithDebugOn:
    @pytest.fixture
    def debug_off(self, settings):
        settings.DEBUG = False
        importlib.reload(demo.urls)
        clear_url_caches()
        yield
        settings.DEBUG = True
        importlib.reload(demo.urls)
        clear_url_caches()

    def test_a_gallery_url_is_not_routed(self, debug_off, client: Client) -> None:
        """FS-009 US-1, scenario 4."""
        assert client.get("/django-cotton-gallery/").status_code == 404

    def test_the_root_url_is_not_routed(self, debug_off, client: Client) -> None:
        """FS-009 US-1, scenario 4."""
        assert client.get("/").status_code == 404

    def test_the_gallery_is_routed_with_debug_on(self, client: Client) -> None:
        assert client.get("/django-cotton-gallery/").status_code == 200


class TestThemePickerOffersTenThemes:
    def test_the_interface_page_carries_ten_distinct_themes(
        self, client: Client
    ) -> None:
        """FS-009 US-2, scenario 1."""
        html = client.get(reverse("django_cotton_gallery:index")).content.decode()

        themes = re.search(r"const THEMES = \[(.*?)\]", html, re.DOTALL).group(1)
        names = re.findall(r"'([\w-]+)'", themes)
        assert len(names) == len(set(names)) == 10
        assert "light" in names
