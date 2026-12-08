from agentguard.policy import Policy


def test_blocked_action_is_denied():
    p = Policy(blocked_actions=["delete_file"])
    assert p.is_action_allowed("delete_file") is False


def test_unlisted_action_is_allowed():
    p = Policy(blocked_actions=["delete_file"])
    assert p.is_action_allowed("search") is True


def test_allowed_domain_passes():
    p = Policy(allowed_domains=["company.com"])
    assert p.is_domain_allowed("company.com") is True


def test_unknown_domain_is_denied():
    p = Policy(allowed_domains=["company.com"])
    assert p.is_domain_allowed("evil.com") is False


def test_loads_from_yaml_file():
    p = Policy.from_file("policies/default.yaml")
    assert p.is_action_allowed("send_money") is False