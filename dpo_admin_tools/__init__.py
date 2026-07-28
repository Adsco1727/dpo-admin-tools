"""Thin admin control-plane consumer for DPO workflows."""

from .admin_ops import apply_repo_admin_update, read_repo_state
from .payloads import validate_repo_admin_payload

__all__ = [
    "apply_repo_admin_update",
    "read_repo_state",
    "validate_repo_admin_payload",
]

__version__ = "0.1.0"
