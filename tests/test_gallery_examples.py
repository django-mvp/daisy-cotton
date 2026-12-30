"""The gallery examples that other entries' descriptions point to.

A component's description names the entry that shows it in use, such as the
card entry for an accordion group or the browser mockup for a loading
indicator. Each test renders one of those slot examples and checks the
composition the description names, so editing the example cannot make the
description untrue unnoticed.
"""

from pathlib import Path

import pytest
from django_cotton_gallery.core.annotations import AnnotationParser

import daisy_cotton

COTTON_DIR = Path(next(iter(daisy_cotton.__path__))).resolve() / "templates" / "cotton"


@pytest.fixture
def example(cotton_render_string_soup):
    """Render one slot example of a component's gallery entry."""

    def render(path, slot=None):
        parsed = AnnotationParser().parse((COTTON_DIR / path).read_text())
        content = next(s.content for s in parsed.slots if s.name == slot)
        return cotton_render_string_soup(content)

    return render


class TestCardEntryExamples:
    def test_the_default_slot_holds_two_accordion_groups_one_bordered(self, example):
        """FS-005 US-5, scenario 7."""
        soup = example("card/index.html")

        groups = {}
        for item in soup.find_all("details"):
            groups.setdefault(item["name"], []).append(item)
        assert sorted(len(items) for items in groups.values()) == [2, 2]
        bordered = [
            name
            for name, items in groups.items()
            if all("border" in item["class"] for item in items)
        ]
        assert len(bordered) == 1

    def test_the_figure_slot_holds_a_hover_gallery_of_images_with_alt_text(
        self, example
    ):
        """FS-005 US-24, scenario 4."""
        gallery = example("card/index.html", "figure").find(class_="hover-gallery")

        images = gallery.find_all("img")
        assert len(images) > 1
        assert all(image["alt"] for image in images)

    def test_the_actions_slot_holds_a_badge_inside_a_button(self, example):
        """FS-005 US-4, scenario 6."""
        soup = example("card/index.html", "actions")

        assert soup.select_one("button .badge") is not None

    def test_the_actions_slot_holds_an_empty_badge(self, example):
        """FS-005 US-4, scenario 6."""
        badges = example("card/index.html", "actions").select("button .badge")

        assert any(not badge.get_text(strip=True) for badge in badges)


class TestTableEntryExample:
    def test_a_status_dot_sits_beside_text_and_a_key_combination_is_shown(
        self, example
    ):
        """FS-005 US-14, scenario 4 and US-15, scenario 3."""
        soup = example("table.html")

        status_cell = soup.select_one("td:has(.status)")
        assert status_cell.get_text(strip=True)
        assert len(soup.select("td kbd")) >= 2


class TestBrowserMockupExample:
    def test_a_named_carousel_has_indicator_links_to_its_slides(self, example):
        """FS-005 US-17, scenario 6."""
        soup = example("mockup/browser.html")

        carousel = soup.find(class_="carousel")
        slides = {item["id"] for item in carousel.find_all(class_="carousel-item")}
        links = {a["href"].lstrip("#") for a in soup.select('a[href^="#"]')}
        assert carousel["aria-label"]
        assert slides and slides <= links

    def test_a_text_comparison_holds_text_in_both_items(self, example):
        """FS-005 US-22, scenario 5."""
        diff = example("mockup/browser.html").find(class_="diff")

        assert diff.find(class_="diff-item-1").get_text(strip=True)
        assert diff.find(class_="diff-item-2").get_text(strip=True)

    def test_a_linked_hover_3d_card_wraps_a_card(self, example):
        """FS-005 US-25, scenario 5."""
        hover = example("mockup/browser.html").select_one("a.hover-3d")

        assert hover["href"]
        assert hover.find(class_="card") is not None

    def test_a_loading_indicator_sits_inside_a_button(self, example):
        """FS-006 US-4, scenario 7."""
        soup = example("mockup/browser.html")

        assert soup.select_one("button .loading") is not None

    def test_the_tooltips_trigger_is_described_by_its_hint(self, example):
        """FS-006 US-6, scenario 7."""
        tooltip = example("mockup/browser.html").find(class_="tooltip")

        hint = tooltip.find(class_="tooltip-content")
        trigger = tooltip.find(attrs={"aria-describedby": True})
        assert hint["id"] == trigger["aria-describedby"]


class TestWindowMockupExample:
    def test_a_conversation_has_both_sides_with_an_avatar_a_header_and_a_status(
        self, example
    ):
        """FS-005 US-19, scenario 7."""
        soup = example("mockup/window.html")

        for side in ("chat-start", "chat-end"):
            messages = soup.find_all(class_=side)
            assert messages
            assert all(m.select_one(".chat-image .avatar") for m in messages)
            assert all(m.find(class_="chat-header") for m in messages)
        assert soup.select(".chat-end .chat-footer")


class TestToastEntryExample:
    def test_it_holds_an_alert_with_an_icon_a_status_alert_and_a_dismissible_alert(
        self, example
    ):
        """FS-006 US-1, scenario 10."""
        alerts = example("toast.html").find_all(class_="alert")

        assert any(alert.find("i") for alert in alerts)
        assert any(alert.get("role") == "status" for alert in alerts)
        assert any(alert.find("button") for alert in alerts)


class TestPhoneMockupExample:
    @pytest.fixture
    def soup(self, example):
        return example("mockup/phone.html")

    def test_the_progress_bars_are_named_and_one_has_no_value(self, soup):
        """FS-006 US-9, scenario 9."""
        bars = soup.find_all("progress")

        assert len({bar["value"] for bar in bars if bar.has_attr("value")}) > 1
        assert sum(not bar.has_attr("value") for bar in bars) == 1
        assert all(bar["aria-label"] for bar in bars)

    def test_the_radial_progress_rings_show_a_size_a_colour_and_custom_content(
        self, soup
    ):
        """FS-006 US-9, the radial progress."""
        rings = soup.find_all(class_="radial-progress")

        assert all(ring["aria-label"] for ring in rings)
        assert any("[--size:" in " ".join(ring["class"]) for ring in rings)
        assert any("text-primary" in ring["class"] for ring in rings)
        assert any(ring.find("i") for ring in rings)

    def test_a_skeleton_card_holds_an_image_an_avatar_and_text_lines(self, soup):
        """FS-006 US-13, scenario 5."""
        card = soup.select_one(".card:has(.skeleton)")

        assert len(card.select(".skeleton")) >= 4
        assert card.select_one(".rounded-full.skeleton") is not None
