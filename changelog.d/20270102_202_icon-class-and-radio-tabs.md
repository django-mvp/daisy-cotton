### Added

- `<c-tabs>` takes `radio`, for a row of radio tabs. The row then has no `role="tablist"`, which may own only tabs, and its radio inputs are announced as a radio group. Add `radio` to existing radio tabs.

### Fixed

- `<c-icon>` written directly on a page no longer takes a `class` variable from the page's context. An icon override should give `class` the same empty default.
