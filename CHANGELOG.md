# Changelog

## [0.2.1](https://github.com/alltuner/silicate/compare/v0.2.0...v0.2.1) (2027-01-02)


### Miscellaneous Chores

* name All Tuner Labs, S.L. as the copyright holder ([#78](https://github.com/alltuner/silicate/issues/78)) ([4e6fc44](https://github.com/alltuner/silicate/commit/4e6fc44dfb8e7d6ab8cefead4bf83d444aebeafc))

## [0.2.0](https://github.com/alltuner/silicate/compare/v0.1.11...v0.2.0) (2026-12-29)


### ⚠ BREAKING CHANGES

* require Python 3.11 or newer ([#77](https://github.com/alltuner/silicate/issues/77))

### Features

* require Python 3.11 or newer ([#77](https://github.com/alltuner/silicate/issues/77)) ([8edf683](https://github.com/alltuner/silicate/commit/8edf6836f0f3fae4f4272ad5716a4321959a78ba))


### Bug Fixes

* font errors, duplicate languages and Path output ([#55](https://github.com/alltuner/silicate/issues/55)) ([c37c026](https://github.com/alltuner/silicate/commit/c37c026b47400f9c0e01d1de8630e3bfdc2e29d6))


### Miscellaneous Chores

* **deps:** update actions/create-github-app-token action to v3.5.0 ([#72](https://github.com/alltuner/silicate/issues/72)) ([cba468e](https://github.com/alltuner/silicate/commit/cba468e6c6332bf22beaddff2ecf076d9ccee6f5))
* **deps:** update dependency pygments to v2.20.0 [security] ([#75](https://github.com/alltuner/silicate/issues/75)) ([1536682](https://github.com/alltuner/silicate/commit/1536682e3190c19cf5b1120c40bdd2eef34c8c44))


### Documentation Updates

* keep the README logo readable on white pages in dark mode ([#71](https://github.com/alltuner/silicate/issues/71)) ([91c5543](https://github.com/alltuner/silicate/commit/91c5543bacf64e47f0725d819e501b95fbc7db52))
* rebuild the site on the All Tuner docs kit ([#51](https://github.com/alltuner/silicate/issues/51)) ([2a3aa9e](https://github.com/alltuner/silicate/commit/2a3aa9ebab9c5fe39d9e5336ceed26ce5900caca))
* use docs kit 0.2.1 ([#59](https://github.com/alltuner/silicate/issues/59)) ([cc6610f](https://github.com/alltuner/silicate/commit/cc6610f259fb33147472b9fa20378c8a42a7c2b6))
* use docs kit 0.3.0 ([#61](https://github.com/alltuner/silicate/issues/61)) ([6b1d97b](https://github.com/alltuner/silicate/commit/6b1d97b5edf72c6a45fee004d1e84a43404cc6ce))
* use docs kit 0.5.0 ([#62](https://github.com/alltuner/silicate/issues/62)) ([a883fbc](https://github.com/alltuner/silicate/commit/a883fbc4d81a04b35f682e34ce4840420ea0a40f))
* use docs kit 0.5.2 and build from a full clone ([#63](https://github.com/alltuner/silicate/issues/63)) ([f6c1f42](https://github.com/alltuner/silicate/commit/f6c1f42378dd6f4e7d4bba59cf89bfeba506617a))
* use docs kit 0.5.3 ([#65](https://github.com/alltuner/silicate/issues/65)) ([e05745c](https://github.com/alltuner/silicate/commit/e05745c0a588cfa406f5eb2e8ea9b36a2d84fa60))
* use docs kit 0.5.4 ([#66](https://github.com/alltuner/silicate/issues/66)) ([221eb54](https://github.com/alltuner/silicate/commit/221eb546ddb409dc49df8c2b62c4d52fd64c35ec))
* use docs kit 0.5.5 ([#67](https://github.com/alltuner/silicate/issues/67)) ([1cc60fd](https://github.com/alltuner/silicate/commit/1cc60fd5a19dd67e2c7b48bffedd656bab61dd0c))
* use docs kit 0.5.6 ([#68](https://github.com/alltuner/silicate/issues/68)) ([1832836](https://github.com/alltuner/silicate/commit/18328364febec311abd1f65681f24418bdbfdfc8))
* use docs kit 0.5.7, with security headers ([#69](https://github.com/alltuner/silicate/issues/69)) ([77b131c](https://github.com/alltuner/silicate/commit/77b131cc095e4ee29ff790fb0497fa67daed05bd))
* use docs kit 0.6.0, with the version line and a readable changelog ([#70](https://github.com/alltuner/silicate/issues/70)) ([5b45a56](https://github.com/alltuner/silicate/commit/5b45a56d235a4f787551f825f72f26271be6ec4e))


### CI/CD Changes

* build the macOS release wheels on the Mac VMs ([#76](https://github.com/alltuner/silicate/issues/76)) ([d486970](https://github.com/alltuner/silicate/commit/d486970668bac86e4f0f7b7f3fd3bee37b374cfc))
* cache Rust and uv builds ([#64](https://github.com/alltuner/silicate/issues/64)) ([8fcb4a5](https://github.com/alltuner/silicate/commit/8fcb4a52c78e88da75f1b2614407253db8e26395))
* read the release app key from the release environment ([#60](https://github.com/alltuner/silicate/issues/60)) ([2da1080](https://github.com/alltuner/silicate/commit/2da10808400ff0dfc8502675db28f80e9a371477))
* run release-please with the release app token ([#56](https://github.com/alltuner/silicate/issues/56)) ([379c47f](https://github.com/alltuner/silicate/commit/379c47f87738abcdffab252034d412d18e0946f9))
* run the macOS jobs on the project's own macOS VMs when they have capacity ([#74](https://github.com/alltuner/silicate/issues/74)) ([1368e9e](https://github.com/alltuner/silicate/commit/1368e9ef5091324034de70ffe16aa564afbd852a))

## [0.1.11](https://github.com/alltuner/silicate/compare/v0.1.10...v0.1.11) (2026-12-14)


### Bug Fixes

* **deps:** update rust crate pyo3 to 0.30 ([#43](https://github.com/alltuner/silicate/issues/43)) ([70853f3](https://github.com/alltuner/silicate/commit/70853f3327f4949a2b09ad05a86847603e1eb8de))


### Miscellaneous Chores

* add the MIT LICENSE file ([#49](https://github.com/alltuner/silicate/issues/49)) ([9be0bff](https://github.com/alltuner/silicate/commit/9be0bffa3bab942b21a15eb8471d231be1cfc6ad))
* **deps:** update astral-sh/setup-uv action to v10.4.2 ([#41](https://github.com/alltuner/silicate/issues/41)) ([57eae0e](https://github.com/alltuner/silicate/commit/57eae0e4859907a1356f182843c488fb6b172fc7))
* **deps:** update python docker tag to v3.15 ([#42](https://github.com/alltuner/silicate/issues/42)) ([fd10e42](https://github.com/alltuner/silicate/commit/fd10e42cf0a74a06607037e4c0d9d41d31f35822))


### Documentation Updates

* link the sponsor page by its trailing-slash URL ([#44](https://github.com/alltuner/silicate/issues/44)) ([0fe34d9](https://github.com/alltuner/silicate/commit/0fe34d991a2ba4882d5e66759ef85601c1f88a85))
* use the carved tool logo from brand.alltuner.com ([#47](https://github.com/alltuner/silicate/issues/47)) ([10ef8b0](https://github.com/alltuner/silicate/commit/10ef8b0ddf2af5af259989684a89613f8660c416))


### CI/CD Changes

* build on macos-latest, since GitHub retired the macos-14 runner ([#48](https://github.com/alltuner/silicate/issues/48)) ([883701c](https://github.com/alltuner/silicate/commit/883701c9461ee848e875ad247e6fcca8002a2039))
* build the docs with just site and deploy with Wrangler ([#46](https://github.com/alltuner/silicate/issues/46)) ([e697357](https://github.com/alltuner/silicate/commit/e6973576e278ce23dabc021b8f6942ef398a3117))
* declare GITHUB_TOKEN permissions per job ([#50](https://github.com/alltuner/silicate/issues/50)) ([31d9047](https://github.com/alltuner/silicate/commit/31d90475c247df8e0f7bf56c63c28bf44c51cb26))

## [0.1.10](https://github.com/alltuner/silicate/compare/v0.1.9...v0.1.10) (2026-10-07)


### CI/CD Changes

* review Renovate PRs with claude-review ([#39](https://github.com/alltuner/silicate/issues/39)) ([d4e9e6a](https://github.com/alltuner/silicate/commit/d4e9e6adedb82e686a123f1bdf2f3cbd09030f98))

## [0.1.9](https://github.com/alltuner/silicate/compare/v0.1.8...v0.1.9) (2026-10-06)


### Miscellaneous Chores

* keep uv.lock version in sync on release ([#37](https://github.com/alltuner/silicate/issues/37)) ([aa87845](https://github.com/alltuner/silicate/commit/aa878456d022d71e80d5740cb922e23a57b00c20))

## [0.1.8](https://github.com/alltuner/silicate/compare/v0.1.7...v0.1.8) (2026-10-06)


### Features

* **site:** publish through the fleet's registry instead of GitHub Pages ([#30](https://github.com/alltuner/silicate/issues/30)) ([39769cf](https://github.com/alltuner/silicate/commit/39769cfc49ff58b7a56b73f2034e46453d360e2b))


### Bug Fixes

* **deps:** update rust crate pyo3 to 0.29 ([#26](https://github.com/alltuner/silicate/issues/26)) ([4a8cec1](https://github.com/alltuner/silicate/commit/4a8cec19467f77ba1612ebbacd410c2e6e4920d7))
* satisfy ruff on the type stub and the export list ([#31](https://github.com/alltuner/silicate/issues/31)) ([963ee6b](https://github.com/alltuner/silicate/commit/963ee6bdf941f59d1cd5c26c23ff45ae9b7befdf))


### Miscellaneous Chores

* **deps:** update actions/checkout action to v7 ([#27](https://github.com/alltuner/silicate/issues/27)) ([8ed7d64](https://github.com/alltuner/silicate/commit/8ed7d645a7d5da92504c8dc6b3776bdfa0d62360))
* **deps:** update astral-sh/setup-uv action to v10 ([#29](https://github.com/alltuner/silicate/issues/29)) ([3fdbf03](https://github.com/alltuner/silicate/commit/3fdbf03cd469718e4d2bcf0351d5dea26e2109c3))
* drop the GitHub Pages jobs from the release workflow ([#33](https://github.com/alltuner/silicate/issues/33)) ([0fba17c](https://github.com/alltuner/silicate/commit/0fba17c694046f37aa22dd7f03cafbdb31bb0991))
* refresh stale uv.lock ([#36](https://github.com/alltuner/silicate/issues/36)) ([b144a93](https://github.com/alltuner/silicate/commit/b144a93657269646e34a2e800824764fd7479ba6))
* use hello@alltuner.com as author email ([#34](https://github.com/alltuner/silicate/issues/34)) ([296934c](https://github.com/alltuner/silicate/commit/296934cece2a2237023e3a27632e2f7cebde8d90))


### CI/CD Changes

* skip claude-review on bot PRs ([#35](https://github.com/alltuner/silicate/issues/35)) ([ccca14b](https://github.com/alltuner/silicate/commit/ccca14b7c6ba992a829539d63228bdbbbbe5e973))

## [0.1.7](https://github.com/alltuner/silicate/compare/v0.1.6...v0.1.7) (2026-05-04)


### Documentation Updates

* standardize README to alltuner brand structure ([#23](https://github.com/alltuner/silicate/issues/23)) ([41a817a](https://github.com/alltuner/silicate/commit/41a817a131d9363a6d3fc10b28df07896c8866a2))

## [0.1.6](https://github.com/alltuner/silicate/compare/v0.1.5...v0.1.6) (2026-05-03)


### Miscellaneous Chores

* **deps:** update actions/upload-pages-artifact action to v5 ([#15](https://github.com/alltuner/silicate/issues/15)) ([5d6f018](https://github.com/alltuner/silicate/commit/5d6f018ddaef4604692c7eca91ad427acc87ca79))
* **deps:** update astral-sh/setup-uv action to v8 ([#16](https://github.com/alltuner/silicate/issues/16)) ([e023541](https://github.com/alltuner/silicate/commit/e023541def9e7f7cc440332f168db4a66e4d1a6e))
* **deps:** update googleapis/release-please-action action to v5 ([#17](https://github.com/alltuner/silicate/issues/17)) ([c4c026b](https://github.com/alltuner/silicate/commit/c4c026b0dea15b20d3a88ee2a7999cd4c7726e9c))


### CI/CD Changes

* allow revert as a conventional PR title type ([#22](https://github.com/alltuner/silicate/issues/22)) ([083ebe3](https://github.com/alltuner/silicate/commit/083ebe3c7a7229033bbbc51ed3a0f144c4157665))
* validate PR titles as conventional commits ([#19](https://github.com/alltuner/silicate/issues/19)) ([2d366cd](https://github.com/alltuner/silicate/commit/2d366cde2a4dd6c576c8224f945d389e953988a4))

## [0.1.5](https://github.com/alltuner/silicate/compare/v0.1.4...v0.1.5) (2026-04-01)


### Miscellaneous Chores

* **deps:** update actions/configure-pages action to v6 ([#12](https://github.com/alltuner/silicate/issues/12)) ([c8577b6](https://github.com/alltuner/silicate/commit/c8577b6427ef758712c38dcb167486a50b83326a))
* **deps:** update actions/deploy-pages action to v5 ([#13](https://github.com/alltuner/silicate/issues/13)) ([4db4e95](https://github.com/alltuner/silicate/commit/4db4e9502fdf75e1db6e13370b96297e40548dbd))

## [0.1.4](https://github.com/alltuner/silicate/compare/v0.1.3...v0.1.4) (2026-03-02)


### Miscellaneous Chores

* **deps:** update github artifact actions ([#9](https://github.com/alltuner/silicate/issues/9)) ([072926e](https://github.com/alltuner/silicate/commit/072926e3479d088616801a8aef6c45c9f733ff3f))

## [0.1.3](https://github.com/alltuner/silicate/compare/v0.1.2...v0.1.3) (2026-02-25)


### Features

* beautify docs, fix code_pad_right bug, add example images ([#5](https://github.com/alltuner/silicate/issues/5)) ([256d25f](https://github.com/alltuner/silicate/commit/256d25fdffe3cf8267d40af912ecb31fa8fac5a4))

## [0.1.2](https://github.com/alltuner/silicate/compare/v0.1.1...v0.1.2) (2026-02-25)


### Bug Fixes

* CI wheel builds and docs sidebar ([#3](https://github.com/alltuner/silicate/issues/3)) ([c7d34ec](https://github.com/alltuner/silicate/commit/c7d34ec28b21e5a8475361217ed4ab1dd358b407))

## [0.1.1](https://github.com/alltuner/silicate/compare/v0.1.0...v0.1.1) (2026-02-25)


### Features

* initial release of Silicate ([c72d77a](https://github.com/alltuner/silicate/commit/c72d77ab9b05fa4a98f2024f2213fe3841619a0d))


### Miscellaneous Chores

* add *.so and *.pyd to gitignore ([#2](https://github.com/alltuner/silicate/issues/2)) ([6ae4ad9](https://github.com/alltuner/silicate/commit/6ae4ad917b1c5dc21759d2049a3e3344ddf45df4))

## Changelog
