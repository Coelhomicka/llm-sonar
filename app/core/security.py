DANGEROUS_PATTERNS = ("subprocess", "os.system", "eval(", "exec(")


def contains_obvious_risk(code: str) -> bool:
    return any(pattern in code for pattern in DANGEROUS_PATTERNS)
