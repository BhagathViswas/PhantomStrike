def describe_priv_esc_paths():
    return [
        {"name":"SUID binaries", "desc":"Look for SUID files"},
        {"name":"World-writable cron", "desc":"Cron jobs writable by non-privileged user"}
    ]
