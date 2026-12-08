import yaml


class Policy:
    def __init__(self, blocked_actions=None, allowed_domains=None):
        self.blocked_actions = set(blocked_actions or [])
        self.allowed_domains = set(allowed_domains or [])

    @classmethod
    def from_file(cls, path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return cls(
            blocked_actions=data.get("blocked_actions", []),
            allowed_domains=data.get("allowed_domains", []),
        )

    def is_action_allowed(self, action: str) -> bool:
        return action not in self.blocked_actions

    def is_domain_allowed(self, domain: str) -> bool:
        return domain in self.allowed_domains