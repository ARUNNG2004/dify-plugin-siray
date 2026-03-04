
Version: 0.1.0 (Foundation Release)

**Purpose**:
    This module is the executable entry point for the Siray AI Dify Plugin.
    It bootstraps logging, initializes the plugin, and starts execution.

**How it works**:
    1. Configures structured logging based on the ``SIRAY_LOG_LEVEL`` env var.
    2. Instantiates the ``SirayPlugin`` class from the ``siray_plugin`` package.
    3. Validates configuration and runs the core plugin logic.

**Usage**:
    Run directly::

        python main.py

    Or import and call programmatically::

        from main import main
        main()

**Environment Variables**:
    SIRAY_API_KEY        — API key for Siray AI (optional for foundation).
    SIRAY_API_BASE_URL   — Override the default API endpoint.
    SIRAY_LOG_LEVEL      — Logging verbosity (default: INFO).

See ``manifest.yaml`` for the full plugin specification.
"""

import sys
import logging

from siray_plugin.config import LOG_LEVEL
from siray_plugin.plugin import SirayPlugin, SirayPluginError


# --------------------------------------------------
# Logging Setup
# --------------------------------------------------

def setup_logging():
    """
    Configure application-wide logging.

    The log level is read from the ``SIRAY_LOG_LEVEL`` environment variable
    (default: ``INFO``).  Output format includes timestamp, level, and message.
    """
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL, logging.INFO),
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )


# --------------------------------------------------
# Entry Point
# --------------------------------------------------

def main():
    """
    Application entry point.

    Sets up logging, creates a :class:`SirayPlugin` instance, initializes it,
    and runs the core logic.  Handles ``KeyboardInterrupt`` and unexpected
    errors gracefully with appropriate exit codes.

    Exit Codes:
        0 — Success or user-initiated interrupt.
        1 — Unhandled runtime error.
        2 — Configuration or plugin error.
    """
    setup_logging()
    logger = logging.getLogger(__name__)

    try:
        plugin = SirayPlugin()
        plugin.initialize()
        plugin.run()
    except KeyboardInterrupt:
        logger.warning("Application interrupted by user.")
        sys.exit(0)
    except SirayPluginError as exc:
        logger.error("Plugin error: %s", exc)
        sys.exit(2)
    except Exception as exc:
        logger.error("Unexpected error: %s", exc, exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
import sys
from dify_plugin import DifyPluginEnv, Plugin

plugin = Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=120))

if __name__ == "__main__":
    plugin.run()
