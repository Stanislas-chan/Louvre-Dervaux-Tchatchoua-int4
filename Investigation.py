from characters import VISITORS, EMPLOYEES

def find_person(code):
    for elem in VISITORS:
        if elem[0] == code:
            return ("visitor", elem[1], elem[2])

    for elem in EMPLOYEES:
        if elem[0] == code:
            return ("employee", elem[1], elem[2])

    return (None, None, None)


import random
from Utils import load_file

def interrogate(detective, code, truth, context):
    category, name, role = find_person(code)

    if category is None:
        return

    for elem in load_file("testimonies.json"):
        if elem["code"] == code:
            if code in (truth["main_culprit"], truth["accomplice"]):
                status = "guilty"
                attitude = "nervous"
            else:
                status = "innocent"
                attitude = "calm"

            if random.randint(1, 10) <= 3:
                if attitude == "nervous":
                    attitude = "calm"
                else:
                    attitude = "nervous"

            print(name, role)
            print(random.choice(elem[status]))
            print("Body language:", attitude)

            if code not in context["interrogated"]:
                context["interrogated"].append(code)
                detective["score"] += 5

            if category == "visitor" and code not in detective["identified_suspects"]:
                detective["identified_suspects"].append(code)

            return