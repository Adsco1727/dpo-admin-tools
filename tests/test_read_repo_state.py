from pathlib import Path

from dpo_ledger_tools import LedgerAPI

from dpo_admin_tools import read_repo_state


def test_can_read_repo_state_rows(tmp_path: Path):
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

    rows = read_repo_state(ledger_path)
    assert len(rows) == 1
    assert rows[0]["repo_slug"] == "Adsco1727/dpo-admin-tools"
