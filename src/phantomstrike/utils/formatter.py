import json
def pretty_format(obj):
    return json.dumps(obj, indent=2, default=str)
