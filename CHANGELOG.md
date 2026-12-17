# Changelog

All notable changes to this project are documented in this file.

## [Unreleased]

### Fixed

- Reject badge overlay scenes shorter than the 4.05s fade timeline in `lower_third_filter` instead of emitting a filter whose fade-out starts after the scene ends.
- Validate planner durations, filter dimensions, SRT timestamps and segment fields before use, with clear errors for invalid values.
- Skip malformed subtitle segments when filtering a time window.

## [0.1.0] - 2026-11-01

### Added

- Initial public release with scene planning, timing and SRT helpers, an offline synthetic demo, and CI.
