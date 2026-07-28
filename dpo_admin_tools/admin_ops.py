"""Thin governed admin workflow operations backed by dpo-ledger-tools."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from dpo_ledger_tools import LedgerAPI

from .payloads import validate_repo_admin_payload


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_repo_state(ledger_path: str | Path) -> list[dict[str, Any]]:
    ledger = LedgerAPI(ledger_path)
    return ledger.read_rows("REPO_STATE")


def apply_repo_admin_update(
    ledger_path: str | Path,
    payload: dict[str, Any],
    *,
    last_pull: str | None = None,
) -> dict[str, Any]:
    data = validate_repo_admin_payload(payload)
    ledger = LedgerAPI(ledger_path)

    notes = f"reason_code={data['reason_code']}"
    if data["notes"]:
        notes = f"{notes} | {data['notes']}"

    updates = {
        "enabled": data["enabled"],
        "status": data["status"],
        "last_pull": last_pull or _utc_now_iso(),
        "notes": notes,
    }

    return ledger.update_row("REPO_STATE", "repo_slug", data["repo_slug"], updates)
