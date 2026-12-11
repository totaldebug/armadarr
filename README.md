<a name="readme-top"></a>

[![Release][release-shield]][release-url]
[![Stargazers][stars-shield]][stars-url]
[![Open in Marketplace][hacs-shield]][hacs-url]

![GitHub last release date][gh-last-release-date]
![GitHub last commit][gh-last-commit]

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Issues][issues-shield]][issues-url]

![codecov][codecov-shield]
![Code size][code-size]

[![MIT License][license-shield]][license-url]
[![LinkedIn][linkedin-shield]][linkedin-url]

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/totaldebug/armadarr">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/totaldebug/armadarr/main/assets/branding/assets/logo.png">
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/totaldebug/armadarr/main/assets/branding/assets/logo-light.png">
      <img src="https://raw.githubusercontent.com/totaldebug/armadarr/main/assets/branding/assets/logo.png" alt="Armadarr Logo" width="450">
    </picture>
  </a>

  <h3 align="center">Armadarr</h3>

  <p align="center">
    Providing the firepower for your media empire.
  </p>
    <br />
    <a href="https://github.com/totaldebug/armadarr/issues/new?assignees=&labels=type%2Fbug&template=bug.yml">Report Bug</a>
    ·
    <a href="https://github.com/totaldebug/armadarr/issues/new?assignees=&labels=type%2Ffeature&template=feature_request.yml">Request Feature</a>
    ·
    <a href="https://github.com/totaldebug/armadarr/discussions">Discussions</a>
</div>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li><a href="#getting-started">Getting Started</a></li>
    <li><a href="#features">Features</a></li>
    <li><a href="#compatibility">Compatibility</a></li>
    <li><a href="#services--blueprints">Services &amp; Blueprints</a></li>
    <li><a href="#troubleshooting--bug-reports">Troubleshooting &amp; Bug Reports</a></li>
    <li><a href="#development">Development</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#sponsor">Sponsor</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

<!-- ABOUT THE PROJECT -->
## About The Project

**Armadarr** is a comprehensive Home Assistant integration for managing your `*Arr` applications (Sonarr, Radarr, Lidarr, Readarr, Prowlarr, Bazarr, Whisparr, and Dispatcharr) from a single, unified integration.

* **One integration for the full `*Arr` stack** - monitor queues, disk space, health warnings, libraries, and upcoming releases across multiple apps and instances (such as Sonarr and Sonarr-4K).
* **Powered by [pyarr](https://github.com/totaldebug/pyarr)** - uses async API clients tailored to each application so entities, buttons, and actions only expose what each app actually supports.
* **Dashboard & automation ready** - fires history events, exposes a Home Assistant calendar, and ships ready-made script blueprints for searching and adding media.

> Want rich upcoming and wanted media cards on your dashboard?
> Pair this integration with the companion [Armadarr Card](https://github.com/totaldebug/armadarr-card).
> Looking to search and request media straight from Lovelace?
> Check out the included [script blueprints](blueprints/README.md).

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

[![Python][python-shield]][python-url]
[![Home Assistant][ha-shield]][ha-url]
[![pyarr][pyarr-shield]][pyarr-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- GETTING STARTED -->
## Getting Started

[![Open in Home Assistant - Add to Marketplace][my-hacs-shield]][hacs-url]

1. Click the **Open in Home Assistant** button above, or add `https://github.com/totaldebug/armadarr` manually as a custom **Integration** repository in HACS / Marketplace.
2. Download **Armadarr** and restart Home Assistant.
3. Add the integration from **Settings -> Devices & Services -> Add Integration -> Armadarr** and enter:
   * **App Type:** Select the application (Sonarr, Radarr, Lidarr, Readarr, Prowlarr, Bazarr, Whisparr, or Dispatcharr).
   * **URL:** Full URL of your instance (e.g. `http://192.168.1.10:8989`).
   * **API Key:** Found in your application settings under **General**.
   * **Verify SSL:** Uncheck if using self-signed certificates.
   * **Upcoming Days / Wanted Count:** Optional display limits shown for media apps (`Sonarr`, `Radarr`, `Lidarr`, `Readarr`, `Whisparr`).

<details>
  <summary>Manual Installation</summary>

1. Download the `custom_components/armadarr` folder from this repository.
2. Copy it into your Home Assistant `config/custom_components/` directory.
3. Restart Home Assistant and configure via **Settings -> Devices & Services**.

</details>

Useful guides:

* [Script Blueprints Guide](blueprints/README.md)
* [Companion Armadarr Card](https://github.com/totaldebug/armadarr-card)
* [Brand & Logo Assets](assets/branding/README.md)
* [Release Notes](https://github.com/totaldebug/armadarr/releases)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Features

### What Sets Armadarr Apart

* **Unified Multi-Instance Management:** Add as many instances of any supported `*Arr` app as you run (e.g. separate HD and 4K Sonarr/Radarr instances) by repeating the config flow.
* **App-Aware Entities & Validation:** Sensors, binary sensors, buttons, and services adapt automatically to each app's API capabilities, and calling a service against a mismatched entry returns a clear error naming the mismatch.
* **Real-Time History Events:** Emits `armadarr_history_event` on the Home Assistant event bus whenever a new record appears in application history (grabbed, downloaded, failed, etc.) with `app_type`, `entry_id`, `event_type`, `source_title`, and `date`.
* **Built-In Upcoming Media Calendar:** Surfaces air dates and release dates directly in the Home Assistant calendar, with enhanced Sonarr titles combining show and episode names (e.g. `"The Mandalorian - Chapter 1"`).
* **Dashboard & Blueprint Ecosystem:** Works seamlessly with [Armadarr Card](https://github.com/totaldebug/armadarr-card) and ships dynamic [script blueprints](blueprints/README.md) that populate quality profiles, metadata profiles, and root folders automatically.

### Core Capabilities

* **Sensors:**
  * **Queue Size:** Number of items currently in the download queue.
  * **Health Warnings:** Count of active system health warnings.
  * **Disk Space:** Real-time free space monitoring for all configured root folders.
  * **Content Counts:** Total Series, Movies, Artists, Authors, Indexers, or Dispatcharr resources.
  * **Missing & Unmonitored Items:** Track missing episodes/movies and unmonitored library entries.
  * **Indexer Errors:** *(Prowlarr only)* Count of indexers with connection errors.
* **Binary Sensors:**
  * **Connectivity:** Monitors whether the application instance is reachable.
  * **Update Available:** Alerts when a newer version is available *(sourced from the app's update endpoint; not offered for Bazarr or Dispatcharr)*.
* **Buttons:**
  * **Restart Application:** Remotely restart the service *(not offered for Dispatcharr)*.
  * **Backup Now:** Trigger an immediate system backup *(not offered for Bazarr)*.
  * **Sync App Indexers:** *(Prowlarr only)* Trigger an indexer sync to connected apps.
  * **Reload Plugins:** *(Dispatcharr only)* Reload installed plugins.
  * **Search Missing Subtitles:** *(Bazarr only)* Search for all wanted series and movie subtitles.
* **Calendar:**
  * **Upcoming Media:** Displays upcoming episodes, movies, albums, and books directly in Home Assistant's Calendar view.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Compatibility

### Home Assistant Versions

| Armadarr Version | Home Assistant Version | Validation Engine | Notes |
| --- | --- | --- | --- |
| `>= 0.5.0` | `>= 2026.10.0` | `probatio` | Migrated config flow and service schemas to `probatio` (`hacs.json`; requires HACS `2.0.5+`). |
| `0.3.0 – 0.4.1` | `2026.6.0 – 2026.9.x` | `voluptuous` | Legacy `voluptuous` schemas; upgrade to `>= 0.5.0` on HA `2026.10+`. |
| `0.1.0 – 0.2.0` | `>= 2026.3.2` | `voluptuous` | Initial releases. |

### Supported Applications

| Application | Domain / Role | Notes |
| --- | --- | --- |
| **Sonarr** | TV series management | Sensors, binary sensors, buttons, calendar, lookup/add services, blueprints. |
| **Radarr** | Movie management | Sensors, binary sensors, buttons, calendar, lookup/add services, blueprints. |
| **Whisparr** | Series / scene management | Same series/episode sensor, calendar, and `add_series` / `lookup_series` capabilities as Sonarr (Whisparr V2 via `pyarr>=7.0.0`). |
| **Lidarr** | Music management | Sensors, binary sensors, buttons, calendar, lookup/add services, metadata profiles, blueprints. |
| **Readarr** | Book management | Sensors, binary sensors, buttons, calendar, lookup/add services, metadata profiles, blueprints. |
| **Prowlarr** | Indexer management | Indexer stats, indexer errors sensor, `Sync App Indexers` button, `sync_indexers` service. |
| **Bazarr** | Subtitle management | Connectivity sensor and `Search Missing Subtitles` button (no update or backup endpoints). |
| **Dispatcharr** | Stream / EPG / plugin management | Stream, channel, EPG, M3U, and plugin controls (`refresh_m3u`, `refresh_epg`, `run_plugin`, `proxy_action`). |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Services & Blueprints

Actions are registered conditionally based on the application types you have configured.

### Common Actions

* **`armadarr.system_task`** - Execute any system command or scheduled task by name (e.g. `RssSync`, `Backup`) or numeric task ID.
* **`armadarr.search_missing`** - Trigger an app-aware search for missing media.
* **`armadarr.search_item`** - Trigger a search for a specific episode, movie, album, or book by `item_id`.
* **`armadarr.delete_queue_item`** - Remove an item from the download queue by `item_id` (with optional `remove_from_client`, `blocklist`, and `skip_redownload` flags).
* **`armadarr.get_config_data`** - Retrieve quality profiles, metadata profiles, and root folders for an instance.

### Media Management & Lookup Actions

Add actions automatically look up an item by title when an external ID is omitted; if multiple matches are returned, an error lists the available options.

* **Add Media:** `armadarr.add_series` (Sonarr / Whisparr), `armadarr.add_movie` (Radarr), `armadarr.add_artist` (Lidarr), `armadarr.add_author` (Readarr).
* **Lookup Media:** `armadarr.lookup_series` (Sonarr / Whisparr), `armadarr.lookup_movie` (TMDB), `armadarr.lookup_artist` (MusicBrainz), `armadarr.lookup_author` (Readarr).

### App-Specific Actions

* **Prowlarr:** `armadarr.sync_indexers`
* **Dispatcharr:** `armadarr.refresh_m3u`, `armadarr.refresh_epg`, `armadarr.run_plugin`, `armadarr.proxy_action` (`change_stream`, `next_stream`, `stop_stream`).

### Script Blueprints

Ready-made [Home Assistant script blueprints](blueprints/README.md) let you search for and add media to Sonarr, Radarr, Lidarr, and Readarr straight from a dashboard, dynamically populating quality profiles, metadata profiles, and root folders with no hardcoded IDs.

Import any blueprint via **Settings -> Automations & scenes -> Blueprints -> Import Blueprint**, for example:

```text
https://github.com/totaldebug/armadarr/blob/main/blueprints/script/armadarr/lookup_series.yaml
```

See the [blueprints guide](blueprints/README.md) for the full list, helper setup, and an example dashboard card.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Troubleshooting & Bug Reports

When reporting a connection issue, missing entity, or service error, attaching a debug log gives us the details needed to reproduce and fix the problem quickly.

### Enable Debug Logging

1. Go to **Settings -> Devices & Services -> Armadarr** and click **Enable debug logging**.
2. Reproduce the issue (wait 1-2 poll cycles or trigger the failing action).
3. Click **Disable debug logging** - Home Assistant will automatically download the filtered log file.

Alternatively, add this to `configuration.yaml` and restart Home Assistant:

```yaml
logger:
  logs:
    custom_components.armadarr: debug
    pyarr: debug
```

> Please redact your API keys and any private hostnames before posting logs publicly, then attach them to a [Bug Report](https://github.com/totaldebug/armadarr/issues/new?assignees=&labels=type%2Fbug&template=bug.yml).

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Development

This project uses [uv](https://docs.astral.sh/uv/) for dependency management, [pytest](https://docs.pytest.org/) for tests, and [pre-commit](https://pre-commit.com/) (`ruff`, `mypy`, `codespell`) for code quality.

```bash
git clone https://github.com/totaldebug/armadarr.git
cd armadarr
uv sync --all-groups
uv run pytest tests
```

To regenerate branding assets after editing source PNGs in `assets/branding/`:

```bash
uv run python assets/branding/build_assets.py
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ROADMAP -->
## Roadmap

See the [open issues](https://github.com/totaldebug/armadarr/issues) and [feature requests](https://github.com/totaldebug/armadarr/issues?q=is%3Aissue+is%3Aopen+label%3Atype%2Ffeature) for a full list of proposed features and known issues.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Sponsor

My projects aren't possible without the support of the community, please consider donating a small amount to keep these projects alive.

[![Sponsor][sponsor-shield]][sponsor-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTRIBUTING -->
## Contributing

Contributions, blueprints, and pull requests are welcome.
See the [contributing guide](CONTRIBUTING.md) and the [Development](#development) section to set up a local environment.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- LICENSE -->
## License

[![MIT License][license-shield]][license-url]

* Copyright © [Total Debug](https://totaldebug.uk).

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTACT -->
## Contact

* [Discord](https://discord.gg/6fmekudc8Q)
* [Discussions](https://github.com/totaldebug/armadarr/discussions)
* [Issues](https://github.com/totaldebug/armadarr/issues)
* [Project Link](https://github.com/totaldebug/armadarr)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

Below is a list of projects and resources that power or complement Armadarr.

* [pyarr](https://github.com/totaldebug/pyarr) - The async Python client powering this integration.
* [Armadarr Card](https://github.com/totaldebug/armadarr-card) - Companion Lovelace card for upcoming and wanted media.
* [Home Assistant](https://www.home-assistant.io/) - The best home automation platform.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[release-shield]: https://img.shields.io/github/v/release/totaldebug/armadarr?color=ff7034&label=Release&sort=semver&style=flat-square
[release-url]: https://github.com/totaldebug/armadarr/releases
[contributors-shield]: https://img.shields.io/github/contributors/totaldebug/armadarr.svg?style=flat-square
[contributors-url]: https://github.com/totaldebug/armadarr/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/totaldebug/armadarr.svg?style=flat-square
[forks-url]: https://github.com/totaldebug/armadarr/network/members
[stars-shield]: https://img.shields.io/github/stars/totaldebug/armadarr.svg?style=flat-square
[stars-url]: https://github.com/totaldebug/armadarr/stargazers
[issues-shield]: https://img.shields.io/github/issues/totaldebug/armadarr.svg?style=flat-square
[issues-url]: https://github.com/totaldebug/armadarr/issues
[license-shield]: https://img.shields.io/github/license/totaldebug/armadarr.svg?style=flat-square
[license-url]: https://github.com/totaldebug/armadarr/blob/main/LICENSE
[linkedin-shield]: https://img.shields.io/badge/-LinkedIn-black.svg?style=flat-square&logo=linkedin&colorB=555
[linkedin-url]: https://linkedin.com/in/marksie1988
[hacs-shield]: https://img.shields.io/badge/Open%20in-Marketplace-orange.svg?style=flat-square&logo=homeassistantcommunitystore&logoColor=white
[hacs-url]: https://my.home-assistant.io/redirect/marketplace_repository/?owner=totaldebug&repository=armadarr&category=integration
[my-hacs-shield]: https://img.shields.io/badge/Open%20in%20Home%20Assistant-Add%20to%20Marketplace-41BDF5.svg?style=flat-square&logo=homeassistant&logoColor=white

[gh-last-release-date]: https://img.shields.io/github/release-date/totaldebug/armadarr?style=flat-square&label=Last%20Release%20Date&logo=github&logoColor=white
[gh-last-commit]: https://img.shields.io/github/last-commit/totaldebug/armadarr.svg?style=flat-square&logo=github&label=Last%20Commit&logoColor=white

[codecov-shield]: https://img.shields.io/codecov/c/github/totaldebug/armadarr?style=flat-square
[code-size]: https://img.shields.io/github/languages/code-size/totaldebug/armadarr?style=flat-square

[sponsor-shield]: https://img.shields.io/badge/sponsor-000?style=flat-square&logo=githubsponsors&logoColor=red
[sponsor-url]: https://github.com/sponsors/marksie1988

[python-shield]: https://img.shields.io/badge/Python-3.14+-3776AB?style=flat-square&logo=python&logoColor=white
[python-url]: https://www.python.org/
[ha-shield]: https://img.shields.io/badge/Home%20Assistant-41BDF5?style=flat-square&logo=homeassistant&logoColor=white
[ha-url]: https://www.home-assistant.io/
[pyarr-shield]: https://img.shields.io/badge/pyarr-000?style=flat-square&logo=github&logoColor=white
[pyarr-url]: https://github.com/totaldebug/pyarr
