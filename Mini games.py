import json

def _load_puzzle(identifier):
    with open("data/puzzles.json", "r", encoding="utf-8") as f:
        puzzle = json.load(f)

    for elem in puzzle:
        if elem["id"] == identifier:
            return elem

    return {}

def _normalize(text):
    text = text.strip().lower()

    replace = {
        "à": "a", "â": "a", "ä": "a", "á": "a", "ã": "a",
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "î": "i", "ï": "i", "í": "i", "ì": "i",
        "ô": "o", "ö": "o", "ó": "o", "ò": "o", "õ": "o",
        "ù": "u", "û": "u", "ü": "u", "ú": "u",
        "ç": "c", "ñ": "n", "ÿ": "y", "ý": "y"
    }

    for elem in replace:
        text = text.replace(elem, replace[elem])

    return text

def logic_puzzle(detective):
    puzzle = _load_puzzle("P01")

    print(puzzle["title"])
    print(puzzle["question"])
    print(puzzle["hint"])

    for i in range(3):
        answer = input("Enter the three-digit code: ")

        if answer == puzzle["answer"]:
            detective["score"] += 10
            print("Correct! The door is open.")
            return True

        else:
            print("Incorrect code.")

    detective["score"] -= 10
    print("You force the door open with a crowbar.")
    return False

def keywords(detective):
    puzzle = _load_puzzle("P02")

    print(puzzle["title"])
    print(puzzle["question"])

    for i in range(3):
        answer = input("Enter the keyword: ")

        if _normalize(answer) == _normalize(puzzle["answer"]):
            detective["score"] += 10
            print("Correct keyword!")
            return True

        else:
            detective["score"] -= 2
            print("Incorrect keyword.")

    print("The correct answer is:", puzzle["answer"])
    return False