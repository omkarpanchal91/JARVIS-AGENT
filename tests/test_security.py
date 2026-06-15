from edith.core.security import PermissionLevel, classify_intent, parse_approval


def test_high_risk_delete_requires_approval() -> None:
    policy = classify_intent("delete my downloads folder")

    assert policy.level == PermissionLevel.HIGH_RISK
    assert policy.requires_approval


def test_normal_create_project() -> None:
    policy = classify_intent("create a python project")

    assert policy.level == PermissionLevel.NORMAL
    assert not policy.requires_approval


def test_approval_phrase_is_exact() -> None:
    assert parse_approval("APPROVE").value == "APPROVED"
    assert parse_approval("approve").value == "CANCELLED"

