"""
Test the per-app-type wiring: which sensors, services and parser each app gets.

Whisparr V2 ("Eros") forks Sonarr v3, so pyarr 7.0.0 models Whisparr using
Sonarr's ``series`` and ``episode`` components rather than Radarr's ``movie``.
These tests pin the grouping at each place it is decided so a regression fails
here rather than silently at runtime.
"""

from __future__ import annotations

import pytest
from homeassistant.core import HomeAssistant

from custom_components.armadarr.parsers import parse_event
from custom_components.armadarr.sensor_descriptions import get_app_specific_sensors
from custom_components.armadarr.services import async_setup_services

# Sample values for the parsed-event test, named so the assertions read clearly.
SAMPLE_RUNTIME = 42
SAMPLE_RATING = 8.5


def test_whisparr_gets_the_same_sensors_as_sonarr() -> None:
    """Whisparr V2 reports series, so its sensor set must match Sonarr's."""
    whisparr = [d.key for d in get_app_specific_sensors("Whisparr")]

    assert whisparr == [d.key for d in get_app_specific_sensors("Sonarr")]
    assert whisparr == ["series_count"]
    assert "movie_count" not in whisparr


@pytest.mark.parametrize(
    ("app_type", "expected"),
    [
        ("Sonarr", ["series_count"]),
        ("Radarr", ["movie_count"]),
        ("Whisparr", ["series_count"]),
        ("Lidarr", ["artist_count"]),
        ("Readarr", ["author_count"]),
    ],
)
def test_media_sensor_keys_per_app(app_type: str, expected: list[str]) -> None:
    """Each media app reports the count of the resource it actually holds."""
    assert [d.key for d in get_app_specific_sensors(app_type)] == expected


async def test_whisparr_registers_series_services_not_movies(
    hass: HomeAssistant,
) -> None:
    """
    Whisparr V2 must get add_series and lookup_series, never the movie pair.

    pyarr 7.0.0 models Whisparr V2 with Sonarr's ``series`` component and no
    ``movie`` component.
    """
    await async_setup_services(hass, "Whisparr")

    assert hass.services.has_service("armadarr", "add_series")
    assert hass.services.has_service("armadarr", "lookup_series")
    assert not hass.services.has_service("armadarr", "add_movie")
    assert not hass.services.has_service("armadarr", "lookup_movie")


def test_whisparr_events_parse_as_series_episodes() -> None:
    """
    A Whisparr V2 calendar event carries Sonarr-shaped episode/series fields.

    Whisparr V2's calendar returns episode resources with a nested ``series``
    object, so the parser must read title, network, genres, and images from
    ``series`` and format ``SxxExx``.
    """
    event = {
        "id": 7,
        "title": "A Scene",
        "seasonNumber": 2,
        "episodeNumber": 3,
        "airDateUtc": "2026-08-21T00:00:00Z",
        "overview": "Scene summary",
        "series": {
            "title": "A Site",
            "network": "A Studio",
            "runtime": SAMPLE_RUNTIME,
            "genres": ["One", "Two"],
            "ratings": {"value": SAMPLE_RATING},
            "images": [{"coverType": "poster", "remoteUrl": "http://img/poster.jpg"}],
        },
    }

    item = parse_event(event, "Whisparr")

    assert item is not None
    assert item["title"] == "A Site"
    assert item["episode"] == "A Scene"
    assert item["number"] == "S02E03"
    assert item["studio"] == "A Studio"
    assert item["runtime"] == SAMPLE_RUNTIME
    assert item["genres"] == "One, Two"
    assert item["rating"] == SAMPLE_RATING
    assert item["poster"] == "http://img/poster.jpg"
