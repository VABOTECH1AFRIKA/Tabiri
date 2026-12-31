class TabiriError(Exception):
    """Base exception for Tabiri."""


class ConfigurationError(TabiriError):
    """Raised when required configuration is invalid."""

