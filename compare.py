import json

with open("data/catalog.json", "r") as file:
    catalog = json.load(file)


def compare_assessments(name1, name2):

    assessment1 = None
    assessment2 = None

    for assessment in catalog:

        if assessment["name"].lower() == name1.lower():
            assessment1 = assessment

        if assessment["name"].lower() == name2.lower():
            assessment2 = assessment

    if assessment1 is None or assessment2 is None:
        return {
            "message": "One or both assessments not found."
        }

    return {
        "assessment_1": assessment1,
        "assessment_2": assessment2
    }