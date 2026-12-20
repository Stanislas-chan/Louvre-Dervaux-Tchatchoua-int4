import os
from utils import load_file

def check():
    if not os.path.exists("data/savegame.json"):
        return False

    if os.path.getsize("data/savegame.json") == 0:
        return False

    save = load_file("savegame.json")

    for elem in ("detective", "context", "truth"):
        if elem not in save or save[elem] is None:
            return False

    return True


def load():
    save = load_file("savegame.json")
    return (save["detective"], save["context"], save["truth"])


import json
import time

def save(detective, context, truth):
    data = {
        "detective": detective,
        "context": context,
        "truth": truth,
        "saved_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    with open("data/savegame.json", "w", encoding="utf-8") as f:
        json.dump(data, f)


def erase():
    data = {
        "detective": None,
        "context": None,
        "truth": None,
        "saved_at": None
    }

    with open("data/savegame.json", "w", encoding="utf-8") as f:
        json.dump(data, f)