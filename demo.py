def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {actual!r}")
    print(f"PASS | {label} | {actual!r}")


def breaking_changes(old, new):
    issues = []
    for key, kind in old["types"].items():
        if new["types"].get(key) != kind:
            issues.append(f"changed or removed field: {key}")
    for key in sorted(new["required"] - old["required"]):
        issues.append(f"new required field: {key}")
    return issues

old = {"types": {"ticket_id": "string"}, "required": {"ticket_id"}}
optional = {"types": {"ticket_id": "string", "queue": "string"}, "required": {"ticket_id"}}
required = {**optional, "required": {"ticket_id", "queue"}}
check("Add optional queue", breaking_changes(old, optional), [])
check("Require queue", breaking_changes(old, required), ["new required field: queue"])
check("Remove ticket ID", breaking_changes(old, {"types": {}, "required": set()}),
      ["changed or removed field: ticket_id"])
