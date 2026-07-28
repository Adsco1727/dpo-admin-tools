"""Payload validation for governed admin actions."""

from __future__ import annotations

from typing import Any

from .errors import AdminPayloadError

ALLOWED_STATUS = {"OK", "FAIL", "NEEDS_UPDATE"}


def validate_repo_admin_payload(payload: dict[str, Any]) -> dict[str, Any]:
    required = ["repo_slug", "status", "operator", "reason_code"]
    missing = [field for field in required if not str(payload.get(field, "")).strip()]
    if missing:
        raise AdminPayloadError(f"missing required payload fields: {', '.join(missing)}")

    status = str(payload["status"]).strip().upper()
    if status not in ALLOWED_STATUS:
        raise AdminPayloadError(f"status must be one of {sorted(ALLOWED_STATUS)}; got '{payload['status']}'")

    enabled = payload.get("enabled")
    if enabled is None:
        enabled = True
    if not isinstance(enabled, bool):
        raise AdminPayloadError("enabled must be bool when provided")

    return {
        "repo_slug": str(payload["repo_slug"]).strip(),
        "status": status,
        "operator": str(payload["operator"]).strip(),
        "reason_code": str(payload["reason_code"]).strip(),
        "enabled": enabled,
        "notes": str(payload.get("notes", "")).strip(),
    }
