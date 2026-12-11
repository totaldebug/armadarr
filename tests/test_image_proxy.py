"""Tests for the Armadarr signed image proxy and sensor artwork URL rewriting."""

from __future__ import annotations

from http import HTTPStatus
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.armadarr.const import (
    CONF_API_KEY,
    CONF_APP_TYPE,
    CONF_AUTH_SCHEME,
    CONF_URL,
    CONF_VERIFY_SSL,
    DOMAIN,
)
from custom_components.armadarr.image_proxy import (
    ArmadarrImageProxyView,
    build_proxy_image_url,
    is_safe_image_path,
    rewrite_media_image_urls,
    sign_image_path,
)
from custom_components.armadarr.sensor import ArmadarrSensor
from custom_components.armadarr.sensor_descriptions import get_media_sensors

TEST_SECRET = "test-image-proxy-secret"  # noqa: S105
TEST_API_KEY = "super-secret-arr-key"


def _make_entry(
    hass: HomeAssistant,
    app_type: str = "Sonarr",
    extra_data: dict[str, object] | None = None,
) -> MockConfigEntry:
    """Create a loaded config entry with an image_secret."""
    data: dict[str, object] = {
        CONF_APP_TYPE: app_type,
        CONF_URL: "http://192.168.1.50:8989",
        CONF_API_KEY: TEST_API_KEY,
        CONF_VERIFY_SSL: False,
    }
    if extra_data:
        data.update(extra_data)

    entry = MockConfigEntry(domain=DOMAIN, data=data)
    entry.add_to_hass(hass)
    entry.runtime_data = SimpleNamespace(
        client=MagicMock(),
        image_secret=TEST_SECRET,
    )
    return entry


def _make_request(hass: HomeAssistant, query: dict[str, str]) -> MagicMock:
    """Build a minimal aiohttp-like request mock."""
    request = MagicMock()
    request.app = {"hass": hass}
    request.query = query
    return request


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("/MediaCover/1/poster.jpg", True),
        ("/api/v3/mediacover/42/fanart.jpg", True),
        ("", False),
        ("MediaCover/1/poster.jpg", False),
        ("//evil.example/poster.jpg", False),
        ("/MediaCover/../config.xml", False),
        ("http://evil.example/poster.jpg", False),
        ("/MediaCover\\poster.jpg", False),
    ],
)
def test_is_safe_image_path(path: str, expected: bool) -> None:
    """Only clean relative paths without traversal or schemes are accepted."""
    assert is_safe_image_path(path) is expected


def test_sensor_rewrites_relative_artwork_without_leaking_api_key(
    hass: HomeAssistant,
) -> None:
    """Sensor attributes must proxy relative URLs and never contain the API key."""
    entry = _make_entry(hass, "Radarr")
    coordinator = MagicMock()
    coordinator.config_entry = entry
    coordinator.data = {
        "calendar": [
            {
                "id": 99,
                "title": "Dune",
                "digitalRelease": "2026-12-20T00:00:00Z",
                "ratings": {"imdb": {"value": 8.2}},
                "images": [
                    {"coverType": "poster", "url": "/MediaCover/99/poster.jpg"},
                    {
                        "coverType": "fanart",
                        "remoteUrl": "https://image.tmdb.org/t/p/original/fanart.jpg",
                    },
                ],
            }
        ]
    }

    upcoming_desc = next(d for d in get_media_sensors() if d.key == "upcoming_media")
    sensor = ArmadarrSensor(coordinator, upcoming_desc)
    attrs = sensor.extra_state_attributes

    items = attrs["data"]
    assert len(items) == 2  # noqa: PLR2004
    movie = items[1]
    assert movie["poster"].startswith(f"/api/armadarr/image/{entry.entry_id}?")
    assert TEST_API_KEY not in movie["poster"]
    assert "apikey" not in movie["poster"]
    assert movie["fanart"] == "https://image.tmdb.org/t/p/original/fanart.jpg"
    assert movie["rating"] == 8.2  # noqa: PLR2004
    assert "data" in ArmadarrSensor._unrecorded_attributes


def test_rewrite_media_image_urls_preserves_remote_urls() -> None:
    """External URLs stay untouched while relative paths become signed proxy URLs."""
    item = {
        "poster": "/MediaCover/5/poster.jpg",
        "fanart": "https://cdn.example/fanart.jpg",
    }
    rewrite_media_image_urls(item, "entry123", TEST_SECRET)

    expected = build_proxy_image_url(
        "entry123", "/MediaCover/5/poster.jpg", TEST_SECRET
    )
    assert item["poster"] == expected
    assert item["fanart"] == "https://cdn.example/fanart.jpg"


async def test_proxy_view_serves_valid_signed_image(hass: HomeAssistant) -> None:
    """Valid signed proxy requests fetch upstream with X-Api-Key header."""
    entry = _make_entry(hass, "Sonarr")
    path = "/MediaCover/12/poster.jpg"
    token = sign_image_path(entry.entry_id, path, TEST_SECRET)

    upstream_response = MagicMock()
    upstream_response.status_code = HTTPStatus.OK
    upstream_response.headers = {"content-type": "image/jpeg; charset=binary"}
    upstream_response.content = b"\xff\xd8\xff\xe0fake-jpeg"

    mock_http_client = MagicMock()
    mock_http_client.get = AsyncMock(return_value=upstream_response)

    view = ArmadarrImageProxyView()
    request = _make_request(hass, {"path": path, "token": token})

    with patch(
        "custom_components.armadarr.image_proxy.get_async_client",
        return_value=mock_http_client,
    ) as mock_get_client:
        response = await view.get(request, entry.entry_id)

    mock_get_client.assert_called_once_with(hass, verify_ssl=False)
    mock_http_client.get.assert_awaited_once_with(
        "http://192.168.1.50:8989/MediaCover/12/poster.jpg",
        headers={"X-Api-Key": TEST_API_KEY},
        follow_redirects=True,
        timeout=15.0,
    )
    assert response.status == HTTPStatus.OK
    assert response.content_type == "image/jpeg"
    assert response.body == b"\xff\xd8\xff\xe0fake-jpeg"


async def test_proxy_view_uses_bearer_for_dispatcharr(hass: HomeAssistant) -> None:
    """Dispatcharr bearer entries authenticate upstream with Authorization Bearer."""
    entry = _make_entry(
        hass,
        "Dispatcharr",
        extra_data={CONF_AUTH_SCHEME: "bearer"},
    )
    path = "/logos/1.png"
    token = sign_image_path(entry.entry_id, path, TEST_SECRET)

    upstream_response = MagicMock()
    upstream_response.status_code = HTTPStatus.OK
    upstream_response.headers = {"content-type": "image/png"}
    upstream_response.content = b"\x89PNG"

    mock_http_client = MagicMock()
    mock_http_client.get = AsyncMock(return_value=upstream_response)

    view = ArmadarrImageProxyView()
    request = _make_request(hass, {"path": path, "token": token})

    with patch(
        "custom_components.armadarr.image_proxy.get_async_client",
        return_value=mock_http_client,
    ):
        response = await view.get(request, entry.entry_id)

    mock_http_client.get.assert_awaited_once_with(
        "http://192.168.1.50:8989/logos/1.png",
        headers={"Authorization": f"Bearer {TEST_API_KEY}"},
        follow_redirects=True,
        timeout=15.0,
    )
    assert response.status == HTTPStatus.OK


async def test_proxy_view_rejects_bad_token_and_traversal(hass: HomeAssistant) -> None:
    """Invalid tokens return 403 and unsafe paths return 400."""
    entry = _make_entry(hass, "Sonarr")
    view = ArmadarrImageProxyView()

    bad_token_req = _make_request(
        hass, {"path": "/MediaCover/1/poster.jpg", "token": "wrong"}
    )
    assert (
        await view.get(bad_token_req, entry.entry_id)
    ).status == HTTPStatus.FORBIDDEN

    traversal_req = _make_request(
        hass, {"path": "/MediaCover/../secret", "token": "any"}
    )
    assert (
        await view.get(traversal_req, entry.entry_id)
    ).status == HTTPStatus.BAD_REQUEST

    missing_entry_req = _make_request(
        hass, {"path": "/MediaCover/1/poster.jpg", "token": "any"}
    )
    assert (
        await view.get(missing_entry_req, "nonexistent")
    ).status == HTTPStatus.NOT_FOUND


async def test_proxy_view_rejects_non_image_upstream_content(
    hass: HomeAssistant,
) -> None:
    """Non-image responses (e.g. HTML or JSON API responses) must return 415."""
    entry = _make_entry(hass, "Sonarr")
    path = "/api/v3/system/status"
    token = sign_image_path(entry.entry_id, path, TEST_SECRET)

    upstream_response = MagicMock()
    upstream_response.status_code = HTTPStatus.OK
    upstream_response.headers = {"content-type": "application/json"}
    upstream_response.content = b'{"secret": true}'

    mock_http_client = MagicMock()
    mock_http_client.get = AsyncMock(return_value=upstream_response)

    view = ArmadarrImageProxyView()
    request = _make_request(hass, {"path": path, "token": token})

    with patch(
        "custom_components.armadarr.image_proxy.get_async_client",
        return_value=mock_http_client,
    ):
        response = await view.get(request, entry.entry_id)

    assert response.status == HTTPStatus.UNSUPPORTED_MEDIA_TYPE
