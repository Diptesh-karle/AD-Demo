from ldap3.utils.conv import escape_filter_chars


def normalize_user_input(raw: str):
    raw = raw.strip()
    return {
        "raw": raw,
        "sam": raw.split("@")[0],
        "upn": raw if "@" in raw else None
    }

def build_filters(user_input: str):
    u = normalize_user_input(user_input)

    esc_raw = escape_filter_chars(u["raw"])
    esc_sam = escape_filter_chars(u["sam"])

    filters = [
        f"(sAMAccountName={esc_sam})",
        f"(mail={esc_raw})",
        f"(name={esc_raw})"
    ]

    if u["upn"]:
        esc_upn = escape_filter_chars(u["upn"])
        filters.insert(1, f"(userPrincipalName={esc_upn})")

    return filters
