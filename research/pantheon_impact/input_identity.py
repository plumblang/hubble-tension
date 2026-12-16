"""Verify the exact study inputs across the addition of offline axis-role indices."""

import hashlib
import json

STANDARD = "d40d2cebafe3791fdca034af444e29dc9b6d9126cf8ccab3e931b98b1fac0ab9"
CURRENT = "24204d4e9d17e39ac924bb3a424870a46651a9617283088f66d5efd5ea558bea"
ROLES = "d5afa78924c0393b4a0039dfa5e13017bfe4e9fa7851cea6daeecaa351ea7939"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()


def same_inputs(path, original=STANDARD, *, indexed=True):
    raw = path.read_bytes()
    if not indexed:
        if sha(raw) != original:
            raise ValueError("different archived lock")
        return
    lock = json.loads(raw)
    if encoded(lock) != raw:
        raise ValueError("noncanonical or duplicate lock fields")
    roles = {
        name: entry.pop("axis_roles")
        for name, entry in lock["artifacts"].items()
        if "axis_roles" in entry
    }
    if sha(json.dumps(roles, sort_keys=True).encode()) != ROLES:
        raise ValueError("changed axis-role index")
    if sha(encoded(lock)) != original:
        raise ValueError("different modules or scientific inputs")
    if original == STANDARD and sha(raw) != CURRENT:
        raise ValueError("different indexed standard library")
