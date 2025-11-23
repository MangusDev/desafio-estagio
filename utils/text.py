def safe_trim(s: str, n: int = 300):
    if not s:
        return s
    return (s[:n] + "…") if len(s) > n else s