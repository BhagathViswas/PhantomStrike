"""
Windows helper module (simulation only) - contains safe descriptions and helper formatters.
"""
def describe_priv_esc_paths():
    return [
        {"name":"Unsafe SvcConfig", "desc":"Service config with weak permissions"},
        {"name":"Unquoted service path", "desc":"Potential unquoted path allowing escalation"}
    ]
