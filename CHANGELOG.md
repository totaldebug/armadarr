# Changelog

## [1.0.0](https://github.com/totaldebug/armadarr/compare/v0.4.1...v1.0.0) (2026-12-11)


### ⚠ BREAKING CHANGES

* upgrade to pyarr 7.0.0, add signed image proxy, and expose WebSocket API
* Requires Home Assistant 2026.10.0 or newer (schema validation migrated from voluptuous to probatio).

### Features

* **brand:** add redesigned Armadarr logo assets and HA brand files ([e0db786](https://github.com/totaldebug/armadarr/commit/e0db7869da93b39815d8475c2d399cbe8ed17ae4))
* **brand:** add redesigned logo assets, HA brand files, and updated README ([001225f](https://github.com/totaldebug/armadarr/commit/001225f31bfed316a93d2c84d68d68de9c7531d3))
* **lidarr:** return metadata profiles from get_config_data ([9ad2d78](https://github.com/totaldebug/armadarr/commit/9ad2d780482c560f579972a18e01368542702ce4))
* **lidarr:** return metadata profiles from get_config_data ([176f611](https://github.com/totaldebug/armadarr/commit/176f6111f77f55a3f7a9be44da7a9cdb02311d25))
* upgrade to pyarr 7.0.0, add signed image proxy, and expose WebSocket API ([ef60e77](https://github.com/totaldebug/armadarr/commit/ef60e77818f3721af3d67af65cb0d403562e2c71))


### Bug Fixes

* **image_proxy:** support both httpx and HA 2026.12 httpx2 responses ([e4cd2aa](https://github.com/totaldebug/armadarr/commit/e4cd2aac7cd1d3e4f0a008cb0fef1a384ea63dcd))
* **services:** use valid *arr command names and payloads ([5e0a11e](https://github.com/totaldebug/armadarr/commit/5e0a11e36bf4b506ff0d46db2b74344a064eb76c))
* **services:** use valid *arr command names and payloads ([7f787ea](https://github.com/totaldebug/armadarr/commit/7f787eaf614650daa53a3d05672037a4a2d0d572))


### Documentation

* **readme:** align README layout and style with lumen ([9c19369](https://github.com/totaldebug/armadarr/commit/9c19369bcf69a197c1ec3334a8893461f3000e18))


### Code Refactoring

* migrate schemas from voluptuous to probatio ([5c72146](https://github.com/totaldebug/armadarr/commit/5c7214620793611f9f726f11d44a1f25a0c1554e))

## [0.4.1](https://github.com/totaldebug/armadarr/compare/v0.4.0...v0.4.1) (2026-08-21)


### Bug Fixes

* **binary_sensor:** derive update_available from the update endpoint ([fe7918d](https://github.com/totaldebug/armadarr/commit/fe7918db8087c4c42c1f90f63d4da03b2095b56c))
* correct update_available sensor and validate service app types ([0d0b710](https://github.com/totaldebug/armadarr/commit/0d0b7107871d21fe97929c88046c618799851641))
* **services:** reject config entries a service cannot serve ([f52509a](https://github.com/totaldebug/armadarr/commit/f52509ae7abd89a08cd1b03be48e37f994671c97))


### Documentation

* note the update sensor's source and service app-type checks ([f3c7ae2](https://github.com/totaldebug/armadarr/commit/f3c7ae2f6edb3f555c20c7df3774fd64827f6cd8))

## [0.4.0](https://github.com/totaldebug/armadarr/compare/v0.3.1...v0.4.0) (2026-08-21)


### ⚠ BREAKING CHANGES

* **deps:** Whisparr now reports movie_count instead of series_count and registers add_movie and lookup_movie instead of add_series and lookup_series. The old Whisparr daily sensors never populated, but their entities will be orphaned and any automation referencing them needs updating.

### Features

* **deps:** upgrade pyarr to 6.8.0 and fix per-app component breakage ([6acb67b](https://github.com/totaldebug/armadarr/commit/6acb67b361d15e01fa2fd94a4f681d82adf00396))
* **deps:** upgrade pyarr to 6.8.0 and fix per-app component breakage ([94bf0f7](https://github.com/totaldebug/armadarr/commit/94bf0f7c93da732c4bb75f785704ab6d3fa67f59))

## [0.3.1](https://github.com/totaldebug/armadarr/compare/v0.3.0...v0.3.1) (2026-07-22)


### Bug Fixes

* honour verify_ssl by requesting matching HA client session ([63823ae](https://github.com/totaldebug/armadarr/commit/63823aec6e460599a162eb596bf9b8a6ccd4f6c4))
* honour verify_ssl by requesting matching HA client session ([e86acbd](https://github.com/totaldebug/armadarr/commit/e86acbd5b57a8dfe4eeb74dd4dba2d6fb70ace19))

## [0.3.0](https://github.com/totaldebug/armadarr/compare/v0.2.0...v0.3.0) (2026-06-25)


### Features

* **blueprints:** add Home Assistant script blueprints ([78d4e17](https://github.com/totaldebug/armadarr/commit/78d4e177f734c4fe3b1854c03680215736aeca2e))


### Bug Fixes

* **deps:** bump Home Assistant to &gt;=2026.6.0 to patch vulnerabilities ([fdb0ca1](https://github.com/totaldebug/armadarr/commit/fdb0ca1dc4dfa547b43504ecdf7e52b0bee28aa3))
* rename package metadata to armadarr ([efc4dbe](https://github.com/totaldebug/armadarr/commit/efc4dbea7bf22d68c85f4a115ab05aa7d6f8c4f6))

## [0.2.0](https://github.com/totaldebug/armadarr/compare/v0.1.1...v0.2.0) (2026-03-31)


### Features

* **prowlarr:** add new sensors for indexer stats ([b7f5030](https://github.com/totaldebug/armadarr/commit/b7f50302ac0c401a06ad370dffe486d151680c42))


### Bug Fixes

* **dispatcharr:** unable to connect and verify status ([8f1c9ec](https://github.com/totaldebug/armadarr/commit/8f1c9ece203e7dd1ede1491f0e34d575c18b2137))

## [0.1.1](https://github.com/totaldebug/armadarr/compare/v0.1.0...v0.1.1) (2026-03-28)


### Bug Fixes

* **prowlarr:** always shows disconnected and 0 indexers ([6f260e4](https://github.com/totaldebug/armadarr/commit/6f260e42af393f17daee69512f2fe657f74cd597))

## 0.1.0 (2026-03-27)


### Features

* add ability to search, update for use with armadarr card ([ee43316](https://github.com/totaldebug/armadarr/commit/ee433165f7e98977933843932b30b5f7cdda9c52))
* initial release ([3ca133f](https://github.com/totaldebug/armadarr/commit/3ca133f3afd868949faeb55aa260722af9d3455f))


### Bug Fixes

* move upcoming / wanted to a sensor instead of service ([8b79dc0](https://github.com/totaldebug/armadarr/commit/8b79dc05fc45d136ba02be2a8b05e951254bb62e))
