"""Package-specific exceptions for admin operations."""

from __future__ import annotations


class AdminToolsError(Exception):
    """Base class for admin tools errors."""


class AdminPayloadError(AdminToolsError, ValueError):
    """Raised when an admin payload is incomplete or invalid."""
