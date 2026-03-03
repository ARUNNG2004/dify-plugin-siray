# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project setup
- MIT License
- Basic documentation files (README, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY)

## [0.1.0] - 2026-03-03

### Added
- **Plugin package structure**: Created `siray_plugin/` package with `__init__.py`,
  `config.py`, and `plugin.py` modules.
- **`SirayPlugin` class**: Core plugin with `initialize()`, `run()`,
  `validate_configuration()`, and `health_check()` methods.
- **Configuration module** (`siray_plugin/config.py`): Centralised constants and
  environment-variable-based settings (`SIRAY_API_KEY`, `SIRAY_API_BASE_URL`,
  `SIRAY_LOG_LEVEL`, `SIRAY_TIMEOUT`, `SIRAY_MAX_RETRIES`).
- **Custom exceptions**: `SirayPluginError` and `ConfigurationError` for
  structured error handling.
- **`manifest.yaml`**: Plugin specification file describing metadata,
  entry point, environment variables, and dependencies.
- **Unit tests**: `tests/test_main.py` and `tests/test_plugin.py` covering
  entry-point logic, plugin lifecycle, configuration validation, and health check.
- **`pyproject.toml`**: Build configuration and tool settings for Black, Flake8,
  isort, pytest, and mypy.
- **`.flake8`**: Standalone Flake8 configuration file.
- **Improved `main.py`**: Comprehensive module docstring with purpose, usage
  examples, and environment variable reference; refactored to use the
  `siray_plugin` package; structured exit codes (0, 1, 2).
- **Updated `README.md`**: Added project structure overview, installation guide,
  programmatic and CLI usage examples, configuration table, testing instructions.
- **Updated `.gitignore`**: Added Python-specific ignore patterns.

---

## Version History

<!--
Template for new versions:

## [X.Y.Z] - YYYY-MM-DD

### Added
- New features

### Changed
- Changes in existing functionality

### Deprecated
- Soon-to-be removed features

### Removed
- Removed features

### Fixed
- Bug fixes

### Security
- Security improvements or vulnerability patches
-->
