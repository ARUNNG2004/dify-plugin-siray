# Dify Plugin Siray

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg?style=flat)](CONTRIBUTING.md)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

Dify plugin integrations maintained by Siray. This repository contains a collection of plugins designed to extend and enhance [Dify](https://dify.ai/) capabilities.

## Table of Contents

- [About](#about)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Testing](#testing)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Maintainers & Mentors](#maintainers--mentors)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## About

Dify Plugin Siray provides plugin integrations that extend the functionality of the Dify platform. These plugins enable additional features and integrations to enhance your Dify experience.

## Project Structure

```
dify-plugin-siray/
├── main.py                  # Entry point — bootstraps and runs the plugin
├── manifest.yaml            # Plugin specification for Dify
├── pyproject.toml           # Build config, tool settings, and metadata
├── siray_plugin/            # Core plugin package
│   ├── __init__.py          # Package exports
│   ├── config.py            # Configuration and environment loading
│   └── plugin.py            # SirayPlugin class — main plugin logic
├── tests/                   # Unit and integration tests
│   ├── __init__.py
│   ├── test_main.py         # Tests for main entry point
│   └── test_plugin.py       # Tests for plugin class
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

## Getting Started

### Prerequisites

- Python **3.9** or higher
- A working [Dify](https://dify.ai/) installation (for runtime integration)
- `pip` package manager

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/siray-ai/dify-plugin-siray.git
   cd dify-plugin-siray
   ```

2. **Create a virtual environment (recommended):**

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/macOS
   .venv\Scripts\activate      # Windows
   ```

3. **Install the package:**

   ```bash
   pip install -e .
   ```

4. **(Optional) Install development dependencies:**

   ```bash
   pip install pytest flake8 black isort mypy
   ```

## Usage

### Running the Plugin

```bash
python main.py
```

### Programmatic Usage

```python
from siray_plugin.plugin import SirayPlugin

plugin = SirayPlugin()
plugin.initialize()
plugin.run()

# Health check
status = plugin.health_check()
print(status)
# {'name': 'Siray AI Dify Plugin', 'version': '0.1.0', 'initialized': True, ...}
```

### As a CLI Command (after install)

```bash
siray-plugin
```

## Configuration

Configuration is managed via environment variables. See `manifest.yaml` for the full specification.

| Variable              | Description                          | Required | Default                      |
|-----------------------|--------------------------------------|----------|------------------------------|
| `SIRAY_API_KEY`       | API key for Siray AI authentication  | No       | *(empty)*                    |
| `SIRAY_API_BASE_URL`  | Base URL for the Siray AI API        | No       | `https://api.siray.ai/v1`   |
| `SIRAY_LOG_LEVEL`     | Logging verbosity                    | No       | `INFO`                       |
| `SIRAY_TIMEOUT`       | HTTP request timeout (seconds)       | No       | `30`                         |
| `SIRAY_MAX_RETRIES`   | Maximum API request retries          | No       | `3`                          |

Set them in your shell or in a `.env` file:

```bash
export SIRAY_API_KEY="your-api-key-here"
export SIRAY_LOG_LEVEL="DEBUG"
```

## Testing

Run the full test suite:

```bash
python -m pytest
```

Run with verbose output:

```bash
python -m pytest -v
```

Lint and format checks:

```bash
flake8 main.py siray_plugin/ tests/
black --check main.py siray_plugin/ tests/
isort --check-only main.py siray_plugin/ tests/
```

## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

Please read our [Contributing Guidelines](CONTRIBUTING.md) before submitting a pull request. For major changes, please open an issue first to discuss what you would like to change.

Don't forget to give the project a star! ⭐

### Community Guidelines

- Read our [Code of Conduct](CODE_OF_CONDUCT.md)
- Check our [Security Policy](SECURITY.md) for reporting vulnerabilities

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for more information.

## Maintainers & Mentors

### Mentors

Our mentors are experienced contributors who guide new contributors and help maintain project quality. They are here to:

- **Guide Contributors**: Provide guidance and support to new and existing contributors
- **Review Code**: Ensure code quality and adherence to project standards
- **Foster Learning**: Create a welcoming environment for learning and growth
- **Drive Development**: Lead technical discussions and shape the project's direction

If you're new to the project, feel free to reach out to our mentors for guidance on:

- Getting started with contributions
- Understanding the codebase and architecture
- Best practices for plugin development
- Code review feedback and improvement suggestions

*Interested in becoming a mentor? Active contributors who demonstrate expertise and a commitment to helping others are welcome to apply!*

## Acknowledgments

- [Dify](https://dify.ai/) - The AI application development platform
- All contributors who help improve this project
- Our mentors who guide and support the community
- The open source community for inspiration and support
