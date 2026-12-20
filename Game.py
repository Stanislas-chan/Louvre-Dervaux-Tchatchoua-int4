import characters
import clues
import investigation
import mini_games
import utils

def press_enter():
    input("Press Enter to continue...")

import random
from characters import VISITORS, EMPLOYEES, CODES
from utils import load_file, write_json

def _generate_game():
    case_types = ["single_thief", "thief_with_accomplice",
                  "frame_up", "fake_theft"]

    case_type = random.choice(case_types)

    main_culprit = None
    accomplice = None
    innocent = None

    if case_type != "fake_theft":
        main_culprit = random.choice(VISITORS)[0]

    if case_type == "thief_with_accomplice":
        accomplice = random.choice(EMPLOYEES)[0]

    if case_type == "frame_up":
        innocent = random.choice(VISITORS)[0]

        while innocent == main_culprit:
            innocent = random.choice(VISITORS)[0]

    base_scores = {}

    for code in CODES:
        base_scores[code] = random.randint(5, 30)

    items = load_file("stolen_items.json")
    initial_theft_value = 0

    for item in items:
        initial_theft_value += item["estimated_value"]

    truth = {
        "main_culprit": main_culprit,
        "accomplice": accomplice,
        "case_type": case_type,
        "innocent": innocent,
        "initial_theft_value": initial_theft_value,
        "base_scores": base_scores
    }

    write_json(truth, "game_truth.json")

    return truth


from characters import VISITORS, CODES
from clues import choose_clues

def _display_status(detective, truth):
    suspects = detective["identified_suspects"]
    clues = detective["found_clues"]
    available_clues = choose_clues(truth["case_type"])

    names = []

    for code in suspects:
        names.append(CODES[code])

    print(f"--- Investigation status — Chapter {detective['chapter']} ---")
    print(f"Detective's score: {detective['score']}")
    print(f"Identified suspects ({len(suspects)}/{len(VISITORS)}):", ", ".join(names))
    print(f"Clues found ({len(clues)}/{len(available_clues)}):", ", ".join(clues))


def _collect_clue(detective, code, truth):
    available = clues.choose_clues(truth["case_type"])
    if code in available and code not in detective["found_clues"]:
        detective["found_clues"].append(code)
        print("[+ Clue", code, "added to your file]")


from utils import load_file, add_to_log

def _chapter1(detective, context, truth):
    print("=" * 60)
    print("CHAPTER 1 — DISCOVERY OF THE THEFT")
    print("=" * 60)

    print("Four jewels have disappeared from the Louvre.")
    print(f"Detective {detective['name']}, your investigation begins.")

    items = load_file("stolen_items.json")

    print("\nList of missing pieces:")

    for item in items:
        print(item["id"], item["name"],
              item["display_case"], item["location"],
              item["estimated_value"], "€")

    print("Total estimated value:", truth["initial_theft_value"], "€")


def _chapter2(detective, context, truth):
    print("CHAPTER 2 - CRIME SCENE INSPECTION")
    print("The scene is sealed off with police tape. You examine the display cases.")
    print("The locks of display cases V12, V14, V16 and V18 are scratched.")
    print("The alarm was disabled from 11:52 p.m. to 12:01 a.m.")
    _collect_clue(detective,"C01", truth)
    utils.add_to_log("Chapter 2 - Alarm disabled. Clue C01 found.")

    print("Only someone who knew the maintenance code could have done this.")
    print("Open the camera room to review the recordings.")
    if mini_games.logic_puzzle(detective):
        print("The code opens the door.")
        utils.add_to_log("Camera room opened with the code.")
    else:
        print("You force the door open with a crowbar.")
        utils.add_to_log("Camera room forced open.")

    print("The footage is being copied. It will be ready in chapter 4.")
    detective["chapter"] = 3
    press_enter()


def _chapter3(detective, context, truth):
    print("CHAPTER 3 - INTERROGATIONS")
    print("Seven visitors were in the museum during the night:")
    for code, name, role in characters.VISITORS:
        print(code, "-", name, "(" + role + ")")
    print("Five employees were on duty:")
    for code, name, role in characters.EMPLOYEES:
        print(code, "-", name, "(" + role + ")")

    print("Type help for the available codes or next to end the interrogations.")
    code = input("Enter a code, help or next: ").strip().upper()
    while code != "NEXT":
        if code == "HELP":
            print("Available codes:", ", ".join(characters.CODES))
        elif code in characters.CODES:
            investigation.interrogate(detective, code, truth, context)
            utils.add_to_log("Questioned " + code)
        else:
            print("Unknown code. Try again.")
        code = input("Enter a code, help or next: ").strip().upper()

    print("A guard gives you the night log on a USB stick.")
    _collect_clue(detective, "C03", truth)
    if mini_games.keywords(detective):
        _collect_clue(detective, "C04", truth)
        utils.add_to_log("Chapter 3 - Keyword found.")
    else:
        print("The log remains unusable.")
        utils.add_to_log("Chapter 3 - Log unusable.")

    if "C05" in clues.choose_clues(truth["case_type"]):
        print("You spot a contradiction in the statements.")
        _collect_clue(detective, "C05", truth)

    utils.add_to_log("Interrogations completed.")
    detective["chapter"] = 4
    press_enter()

    import savegame

    def start_investigation(detective):
        resumed = False

        if savegame.check():
            answer = input("Resume saved game? (yes/no): ").strip().lower()

            if answer == "yes":
                detective, context, truth = savegame.load()
                resumed = True
                _display_status(detective, truth)

        if not resumed:
            truth = _generate_game()
            context = {"interrogated": []}

        while detective["chapter"] < 6:

            if detective["chapter"] == 1:
                _chapter1(detective, context, truth)

            elif detective["chapter"] == 2:
                _chapter2(detective, context, truth)

            elif detective["chapter"] == 3:
                _chapter3(detective, context, truth)

            elif detective["chapter"] == 4:
                _chapter4(detective, context, truth)

            elif detective["chapter"] == 5:
                _chapter5(detective, context, truth)

            savegame.save(detective, context, truth)

        _chapter6(detective, context, truth)

        savegame.erase()
