import json, os

DEFAULTS = {
    "port": "",
    "baud": 115200
}

def load(path):
    settings = dict(DEFAULTS)
    try:
        with open(path, "r", encoding="utf-8") as file:
            saved = json.load(file)
        for key in DEFAULTS:
            if key in saved:
                settings[key] = saved[key]
    except (OSError, ValueError, TypeError):
        pass
    return settings

def save(path, port, baud):
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"port": port, "baud": baud}, file, indent=2)
    except OSError:
        pass