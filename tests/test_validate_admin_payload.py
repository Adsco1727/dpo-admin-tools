import pytest

from dpo_admin_tools.errors import AdminPayloadError
from dpo_admin_tools.payloads import validate_repo_admin_payload


def test_can_validate_admin_payload():
    payload = {
        "repo_slug": "Adsco1727/dpo-admin-tools",
        "status": "needs_update",
        "operator": "DPO",
        "reason_code": "POLICY_REVIEW",
        "enabled": False,
        "notes": "manual hold",
    }
    normalized = validate_repo_admin_payload(payload)

    assert normalized["status"] == "NEEDS_UPDATE"
    assert normalized["enabled"] is False



def test_invalid_admin_payload_is_rejected():
    with pytest.raises(AdminPayloadError):
        validate_repo_admin_payload(
            {
                "repo_slug": "Adsco1727/dpo-admin-tools",
                "status": "ship-it",
                "operator": "DPO",
                "reason_code": "POLICY_REVIEW",
            }
        )
