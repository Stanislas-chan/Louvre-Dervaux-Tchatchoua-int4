import json

def _read_characters (file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        data = json.load(f)

    t1 = []
    for elem in data:
        t1.append((elem['code'], elem['name'], elem['role']))

    return tuple(t1)

VISITORS = _read_characters("data/visitors.json")
EMPLOYEES = _read_characters("data/employees.json")

CODES = {}

for elem in VISITORS:
    CODES[elem[0]] = elem[1]

for elem in EMPLOYEES:
    CODES[elem[0]] = elem[1]