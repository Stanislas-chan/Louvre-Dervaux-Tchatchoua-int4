import utils
import characters


def choose_clues(case_type):
    if case_type == "fake_theft":
        return ["C01", "C07", "C09", "C10"]

    codes = ["C01", "C02", "C03", "C04", "C05", "C06", "C07"]
    if case_type == "frame_up":
        codes.append("C08")
    return codes


def _targets(role, truth):
    implicated = []
    cleared = []
    culprit = truth["main_culprit"]
    innocent = truth["innocent"]
    target = None

    if role == "alarm_bypass" or role == "contradictory_testimony":
        target = truth["accomplice"]
        if target == None:
            target = culprit
    elif role == "glove_prints" or role == "timeline_gap":
        target = culprit
    elif role == "camera_footage":
        if truth["case_type"] == "frame_up":
            target = innocent
        else:
            target = culprit
    elif role == "frame_up":
        target = innocent
    elif role == "solid_alibi" or role == "fake_theft":
        for visitor in characters.VISITORS:
            code = visitor[0]
            if role == "fake_theft" or (code != culprit and code != innocent):
                cleared.append(code)

    if target != None:
        implicated.append(target)
    return implicated, cleared


def found_cards(detective, truth):
    cards = []
    all_cards = utils.load_file("clues.json")
    for code in detective["found_clues"]:
        for card in all_cards:
            if card["id"] == code:
                implicated, cleared = _targets(card["role"], truth)
                card["implicated"] = implicated
                card["cleared"] = cleared
                cards.append(card)
    return cards


def analyze(detective, truth):
    scores = {}
    for code in truth["base_scores"]:
        scores[code] = truth["base_scores"][code]

    for card in found_cards(detective, truth):
        for code in card["implicated"]:
            scores[code] += 15
            if scores[code] > 100:
                scores[code] = 100
        for code in card["cleared"]:
            scores[code] -= 20
            if scores[code] < 0:
                scores[code] = 0

    hypotheses = []
    for code in scores:
        name = characters.CODES[code]
        if scores[code] >= 70:
            hypotheses.append(name + " is highly suspicious. Focus the search on them.")
        elif scores[code] >= 45:
            hypotheses.append(name + " is suspicious. Question them first.")
        elif scores[code] <= 10:
            hypotheses.append(name + " is practically cleared.")

    detective["hypotheses"] = hypotheses
    return scores


def display_cards(detective, truth):
    cards = found_cards(detective, truth)
    if len(cards) == 0:
        print("No clues found yet.")
    for card in cards:
        print(card["title"])
        print(card["text"])


def display_scores(scores):
    print("--- Suspicion scores (out of 100) ---")
    for code, score in utils.sort_scores(scores):
        print(characters.CODES[code], score)
