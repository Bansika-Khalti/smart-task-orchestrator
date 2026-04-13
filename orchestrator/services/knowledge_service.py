DATA = {
    "capital of nepal": "Kathmandu",
    "who is einstein": "Albert Einstein was a scientist"
}

def get_answer(query):
    return DATA.get(query.lower(), "No data found")