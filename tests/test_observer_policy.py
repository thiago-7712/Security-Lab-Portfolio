import json
from pathlib import Path


PROPOSED_POLICY = (
    Path(__file__).resolve().parents[1]
    / "infra"
    / "observer-role-policy-proposed.json"
)


def load_proposed_policy():
    return json.loads(PROPOSED_POLICY.read_text(encoding="utf-8"))


def test_observer_policy_uses_a_restricted_action_allowlist_and_scoped_resources():
    policy = load_proposed_policy()
    allowed_actions = {
        "sqs:ReceiveMessage",
        "sqs:GetQueueAttributes",
        "s3:PutObject",
        "kms:Sign",
        "logs:CreateLogStream",
        "logs:PutLogEvents",
    }

    assert policy["Version"] == "2012-10-17"
    assert policy["Statement"]

    for statement in policy["Statement"]:
        actions = statement["Action"]
        if isinstance(actions, str):
            actions = [actions]
        assert statement["Effect"] == "Allow"
        assert statement["Resource"] != "*"
        assert set(actions) <= allowed_actions


def test_observer_policy_excludes_admin_and_destructive_permissions():
    policy = load_proposed_policy()
    actions = set()

    for statement in policy["Statement"]:
        statement_actions = statement["Action"]
        if isinstance(statement_actions, str):
            statement_actions = [statement_actions]
        actions.update(statement_actions)

    forbidden = {
        "s3:*",
        "kms:Decrypt",
        "kms:CreateGrant",
        "logs:DeleteLogGroup",
        "iam:PassRole",
        "lambda:UpdateFunctionConfiguration",
        "sqs:DeleteMessage",
    }

    assert actions.isdisjoint(forbidden)
