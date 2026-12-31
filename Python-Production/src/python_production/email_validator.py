import re

_LOCAL_PART_RE = re.compile(
    r"^[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+)*$"
)
_DOMAIN_LABEL_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$")
_TLD_RE = re.compile(r"^(?:[A-Za-z]{2,}|xn--[A-Za-z0-9]{2,})$", re.IGNORECASE)


def is_valid_email(s: str) -> bool:
    """Return True if ``s`` is a reasonably well-formed email address."""
    if not isinstance(s, str) or not s or len(s) > 254:
        return False

    if s.count("@") != 1:
        return False

    local, domain = s.split("@")
    if not (1 <= len(local) <= 64) or not (1 <= len(domain) <= 253):
        return False

    if not _LOCAL_PART_RE.match(local):
        return False

    labels = domain.split(".")
    if len(labels) < 2:
        return False

    if not all(_DOMAIN_LABEL_RE.match(label) for label in labels):
        return False

    return bool(_TLD_RE.match(labels[-1]))
