import json


def path(name):
    return (f"data/{name}.json")

def load_file(name):
    with open(name, 'r', encoding='utf-8') as f:
        content = json.load(f)
        return content

def write_json(name, data):
    with open(name, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_to_log(message):
    with open('data/investigation_log.txt', 'a', encoding='utf-8') as f:
        f.write(message)
import os
def replace_report(content):
    path="data/final_report.txt"
    if os.path.exists(path):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
def sort_scores(scores):
    ranking=[]
    for code in scores:
        ranking.append(code,scores[code])
    for i in range (len(ranking)):
        for j in range(i+1,len(ranking)):
            if ranking[j][1]>ranking[i][1]:
                temp=ranking[i]
                ranking[i]=ranking[j]
                ranking[j]=temp
    return ranking


