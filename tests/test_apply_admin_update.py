from pathlib import Path

from dpo_ledger_tools import LedgerAPI

from dpo_admin_tools import apply_repo_admin_update


def test_can_write_deterministic_repo_state_update(tmp_path: Path):
    ledger_path = tmp_path / "operator_ledger.xlsx"
    ledger = LedgerAPI(ledger_path)
    ledger.ensure_exists()

    ledger.append_row(
        "REPO_STATE",
        {
            "repo_name": "dpo-admin-tools",
            "repo_slug": "Adsco1727/dpo-admin-tools",
            "wave": 5,
            "enabled": True,
            "status": "OK",
            "notes": "seed",
        },
    )

    result = apply_repo_admin_update(
        ledger_path,
        {
            "repo_slug": "Adsco1727/dpo-admin-tools",
            "status": "NEEDS_UPDATE",
            "operator": "DPO",
            "reason_code": "POLICY_REVIEW",
            "enabled": False,
            "notes": "manual hold",
        },
        last_pull="2026-07-28T15:00:00Z",
    )

    assert result["status"] == "NEEDS_UPDATE"
    assert result["enabled"] is False
    assert result["last_pull"] == "2026-07-28T15:00:00Z"
    assert "reason_code=POLICY_REVIEW" in result["notes"]
