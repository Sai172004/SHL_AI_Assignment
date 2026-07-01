import json

with open("data/catalog.json", "r") as file:
    catalog = json.load(file)


def get_reply(messages):

    conversation = ""

    for message in messages:
        if message.role == "user":
            conversation += message.content.lower() + " "

    recommendations = []

    for assessment in catalog:

        matched = False

        # Match skills
        for skill in assessment["skills"]:
            if skill.lower() in conversation:
                matched = True

        # Match roles
        for role in assessment["roles"]:
            if role.lower() in conversation:
                matched = True

        if matched:
            recommendations.append({
                "name": assessment["name"],
                "url": assessment["url"]
            })

    recommendations = recommendations[:10]

    if len(recommendations) == 0:
        return {
            "reply": "Please tell me the job role or required skills.",
            "recommendations": [],
            "end_of_conversation": False
        }

    return {
        "reply": f"I found {len(recommendations)} matching assessments.",
        "recommendations": recommendations,
        "end_of_conversation": True
    }