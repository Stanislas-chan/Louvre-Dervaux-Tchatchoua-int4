import characters
import clues
import investigation
import mini_games
import utils


def _collect_clue(detective, code, truth):
    available = clues.choose_clues(truth["case_type"])
    if code in available and code not in detective["found_clues"]:
        detective["found_clues"].append(code)
        print("[+ Clue", code, "added to your file]")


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
