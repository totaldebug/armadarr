"""Tests for the Armadarr WebSocket API."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.armadarr.const import (
    CONF_API_KEY,
    CONF_APP_TYPE,
    CONF_URL,
    DOMAIN,
)
from custom_components.armadarr.websocket_api import (
    async_refresh_entries,
    ws_get_data,
    ws_list_instances,
)

TEST_API_KEY = "ws-secret-api-key"


def _add_loaded_entry(
    hass: HomeAssistant,
    app_type: str,
    title: str,
    std_data: dict[str, object],
    daily_data: dict[str, object],
) -> MockConfigEntry:
    """Create and register a loaded MockConfigEntry with coordinator data."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title=title,
        data={
            CONF_APP_TYPE: app_type,
            CONF_URL: "http://localhost:8989",
            CONF_API_KEY: TEST_API_KEY,
        },
    )
    entry.add_to_hass(hass)

    std_coord = MagicMock()
    std_coord.data = std_data
    std_coord.async_request_refresh = AsyncMock()

    daily_coord = MagicMock()
    daily_coord.data = daily_data
    daily_coord.async_request_refresh = AsyncMock()

    entry.runtime_data = SimpleNamespace(
        client=MagicMock(),
        standard_coordinator=std_coord,
        daily_coordinator=daily_coord,
        image_secret="ws-test-secret",  # noqa: S106
    )
    return entry


def test_ws_list_instances_returns_capabilities(hass: HomeAssistant) -> None:
    """armadarr/list_instances lists all loaded entries with capability flags."""
    sonarr = _add_loaded_entry(hass, "Sonarr", "Sonarr HD", {}, {})
    prowlarr = _add_loaded_entry(hass, "Prowlarr", "Prowlarr", {}, {})

    connection = MagicMock()
    ws_list_instances(hass, connection, {"id": 1, "type": "armadarr/list_instances"})

    connection.send_result.assert_called_once()
    msg_id, payload = connection.send_result.call_args.args
    assert msg_id == 1
    by_id = {inst["entry_id"]: inst for inst in payload["instances"]}
    assert by_id[sonarr.entry_id]["capabilities"]["media"] is True
    assert by_id[sonarr.entry_id]["capabilities"]["queue"] is True
    assert by_id[sonarr.entry_id]["capabilities"]["search_add"] is True
    assert by_id[prowlarr.entry_id]["capabilities"]["media"] is False


def test_ws_get_data_aggregates_media_queue_status_and_history(
    hass: HomeAssistant,
) -> None:
    """armadarr/get_data returns proxied media, queue, status, and history."""
    entry = _add_loaded_entry(
        hass,
        "Sonarr",
        "Sonarr Main",
        std_data={
            "system_status": {"version": "4.0.19"},
            "update": [{"version": "4.0.20", "latest": True, "installed": False}],
            "health": [
                {
                    "type": "warning",
                    "source": "IndexerCheck",
                    "message": "Indexer unavailable",
                    "wikiUrl": "https://wiki.servarr.com",
                }
            ],
            "root_folder": [
                {
                    "path": "/tv",
                    "freeSpace": 100 * 1024**3,
                    "totalSpace": 500 * 1024**3,
                }
            ],
            "queue": {
                "totalRecords": 1,
                "records": [
                    {
                        "id": 501,
                        "title": "Severance S02E01",
                        "status": "downloading",
                        "trackedDownloadStatus": "ok",
                        "trackedDownloadState": "downloading",
                        "statusMessages": [{"title": "Info", "messages": ["All good"]}],
                        "size": 2000,
                        "sizeleft": 500,
                        "timeleft": "00:05:12",
                        "protocol": "usenet",
                        "downloadClient": "SABnzbd",
                        "quality": {"quality": {"name": "WEBDL-1080p"}},
                    }
                ],
            },
            "calendar": [
                {
                    "id": 10,
                    "title": "Pilot",
                    "seasonNumber": 1,
                    "episodeNumber": 1,
                    "airDateUtc": "2026-12-15T20:00:00Z",
                    "series": {
                        "title": "Andor",
                        "network": "Disney+",
                        "images": [
                            {"coverType": "poster", "url": "/MediaCover/10/poster.jpg"}
                        ],
                    },
                }
            ],
            "history": [
                {
                    "id": 900,
                    "eventType": "grabbed",
                    "sourceTitle": "Andor.S01E01.1080p",
                    "date": "2026-12-10T18:00:00Z",
                    "quality": {"quality": {"name": "WEBDL-1080p"}},
                }
            ],
        },
        daily_data={
            "missing_count": 3,
            "unmonitored_count": 1,
            "wanted": [
                {
                    "id": 11,
                    "title": "Episode 2",
                    "seasonNumber": 1,
                    "episodeNumber": 2,
                    "airDateUtc": "2026-12-01T20:00:00Z",
                    "series": {"title": "Andor"},
                }
            ],
        },
    )

    connection = MagicMock()
    ws_get_data(
        hass,
        connection,
        {"id": 2, "type": "armadarr/get_data", "entry_ids": [entry.entry_id]},
    )

    msg_id, payload = connection.send_result.call_args.args
    assert msg_id == 2  # noqa: PLR2004
    assert len(payload["upcoming"]) == 1
    assert payload["upcoming"][0]["poster"].startswith(
        f"/api/armadarr/image/{entry.entry_id}?"
    )
    assert TEST_API_KEY not in payload["upcoming"][0]["poster"]

    assert len(payload["wanted"]) == 1
    assert payload["wanted"][0]["number"] == "S01E02"

    assert len(payload["queue"]) == 1
    queue_item = payload["queue"][0]
    assert queue_item["id"] == 501  # noqa: PLR2004
    assert queue_item["progress"] == 75.0  # noqa: PLR2004
    assert queue_item["quality"] == "WEBDL-1080p"
    assert queue_item["status_messages"] == ["All good"]

    assert len(payload["history"]) == 1
    assert payload["history"][0]["event_type"] == "grabbed"

    assert len(payload["status"]) == 1
    status = payload["status"][0]
    assert status["connected"] is True
    assert status["version"] == "4.0.19"
    assert status["update_available"] is True
    assert status["latest_version"] == "4.0.20"
    assert status["missing_count"] == 3  # noqa: PLR2004
    assert status["health"][0]["message"] == "Indexer unavailable"
    assert status["disk_space"][0]["free_gb"] == 100.0  # noqa: PLR2004


async def test_ws_refresh_requests_coordinator_updates(hass: HomeAssistant) -> None:
    """armadarr/refresh refreshes the requested coordinator scopes."""
    entry = _add_loaded_entry(hass, "Radarr", "Radarr", {}, {})

    refreshed = await async_refresh_entries(hass, [entry.entry_id], "all")

    entry.runtime_data.standard_coordinator.async_request_refresh.assert_awaited_once()
    entry.runtime_data.daily_coordinator.async_request_refresh.assert_awaited_once()
    assert refreshed == [entry.entry_id]
