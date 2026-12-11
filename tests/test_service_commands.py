"""
Test the command names and payloads sent by Armadarr's command services.

The *arr APIs resolve ``POST /command`` names by matching against their C#
``*Command`` classes via LINQ ``.Single(...)``, so an unknown name (such as
``MovieSearch`` instead of ``MoviesSearch``, ``MissingSeriesSearch`` instead of
``MissingEpisodeSearch``, or ``AppIndexerSync`` instead of
``ApplicationIndexerSync``) returns HTTP 500 with
``Sequence contains no matching element``. Similarly, Lidarr and Readarr's
``wanted/missing`` records carry album and book IDs respectively, so
``search_item`` must dispatch ``AlbumSearch``/``BookSearch`` rather than
``ArtistSearch``/``AuthorSearch``.

These tests exercise the real pyarr clients with their HTTP transport stubbed
so the exact JSON payload posted to ``command`` is verified per app type.
"""

from __future__ import annotations

from typing import Any
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from homeassistant.core import HomeAssistant, ServiceCall
from pyarr import (
    AsyncLidarr,
    AsyncProwlarr,
    AsyncRadarr,
    AsyncReadarr,
    AsyncSonarr,
    AsyncWhisparr,
)
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.armadarr.const import (
    CONF_API_KEY,
    CONF_APP_TYPE,
    CONF_URL,
    CONF_VERIFY_SSL,
    DOMAIN,
)
from custom_components.armadarr.services.handlers import (
    async_handle_search_item,
    async_handle_search_missing,
    async_handle_sync_indexers,
)

CLIENTS: dict[str, type[Any]] = {
    "Sonarr": AsyncSonarr,
    "Radarr": AsyncRadarr,
    "Whisparr": AsyncWhisparr,
    "Lidarr": AsyncLidarr,
    "Readarr": AsyncReadarr,
    "Prowlarr": AsyncProwlarr,
}

SAMPLE_ITEM_ID = 42


def _entry_with_client(
    hass: HomeAssistant, app_type: str
) -> tuple[MockConfigEntry, Any]:
    """Register a config entry for ``app_type`` backed by a real pyarr client."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        data={
            CONF_APP_TYPE: app_type,
            CONF_URL: "http://localhost:8989",
            CONF_API_KEY: "test-api-key",
            CONF_VERIFY_SSL: True,
        },
    )
    entry.add_to_hass(hass)

    client = CLIENTS[app_type]("http://localhost:8989", "test-api-key")
    runtime_data = MagicMock()
    runtime_data.client = client
    entry.runtime_data = runtime_data
    return entry, client


@pytest.mark.parametrize(
    ("app_type", "expected_payload"),
    [
        ("Sonarr", {"name": "EpisodeSearch", "episodeIds": [SAMPLE_ITEM_ID]}),
        ("Radarr", {"name": "MoviesSearch", "movieIds": [SAMPLE_ITEM_ID]}),
        ("Whisparr", {"name": "EpisodeSearch", "episodeIds": [SAMPLE_ITEM_ID]}),
        ("Lidarr", {"name": "AlbumSearch", "albumIds": [SAMPLE_ITEM_ID]}),
        ("Readarr", {"name": "BookSearch", "bookIds": [SAMPLE_ITEM_ID]}),
    ],
)
async def test_search_item_sends_valid_command_payload(
    hass: HomeAssistant,
    app_type: str,
    expected_payload: dict[str, Any],
) -> None:
    """Each media app must receive its exact search command name and ID list key."""
    entry, client = _entry_with_client(hass, app_type)
    call = ServiceCall(
        hass,
        DOMAIN,
        "search_item",
        {"entry_id": entry.entry_id, "item_id": SAMPLE_ITEM_ID},
    )

    with patch.object(
        client.http_utils, "request", new=AsyncMock(return_value={})
    ) as mock_request:
        await async_handle_search_item(hass, call)

    mock_request.assert_awaited_once_with(
        "command", method="POST", json_data=expected_payload
    )


@pytest.mark.parametrize(
    ("app_type", "expected_command"),
    [
        ("Sonarr", "MissingEpisodeSearch"),
        ("Radarr", "MissingMoviesSearch"),
        ("Whisparr", "MissingEpisodeSearch"),
        ("Lidarr", "MissingAlbumSearch"),
        ("Readarr", "MissingBookSearch"),
    ],
)
async def test_search_missing_sends_valid_command_name(
    hass: HomeAssistant,
    app_type: str,
    expected_command: str,
) -> None:
    """Each media app must receive its exact missing-media search command name."""
    entry, client = _entry_with_client(hass, app_type)
    call = ServiceCall(
        hass,
        DOMAIN,
        "search_missing",
        {"entry_id": entry.entry_id},
    )

    with patch.object(
        client.http_utils, "request", new=AsyncMock(return_value={})
    ) as mock_request:
        await async_handle_search_missing(hass, call)

    mock_request.assert_awaited_once_with(
        "command", method="POST", json_data={"name": expected_command}
    )


async def test_sync_indexers_sends_application_indexer_sync(
    hass: HomeAssistant,
) -> None:
    """Prowlarr's indexer sync command is ApplicationIndexerSync, not AppIndexerSync."""
    entry, client = _entry_with_client(hass, "Prowlarr")
    call = ServiceCall(
        hass,
        DOMAIN,
        "sync_indexers",
        {"entry_id": entry.entry_id},
    )

    with patch.object(
        client.http_utils, "request", new=AsyncMock(return_value={})
    ) as mock_request:
        await async_handle_sync_indexers(hass, call)

    mock_request.assert_awaited_once_with(
        "command", method="POST", json_data={"name": "ApplicationIndexerSync"}
    )
