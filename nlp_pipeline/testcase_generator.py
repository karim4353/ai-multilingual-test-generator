from typing import List, Dict
from .parser import parse_user_story, LANG_TEMPLATES

def generate_testcases(text: str, lang: str='en') -> List[Dict]:
    parsed = parse_user_story(text)
    templates = LANG_TEMPLATES.get(lang, LANG_TEMPLATES['en'])
    # create 1-3 testcases based on acceptance keywords
    base = parsed['action']
    t1 = {
        'id':'TC-1', 'title':f"Verify {parsed['actor']} {base}",
        'given':f"{templates['given']} the user is logged in",
        'when':f"{templates['when']} the user performs: {base}",
        'then':f"{templates['then']} the expected outcome occurs",
    }
    t2 = {
        'id':'TC-2', 'title':f"Negative: invalid input for {parsed['actor']}",
        'given':f"{templates['given']} the user has invalid data",
        'when':f"{templates['when']} the user submits the data",
        'then':f"{templates['then']} an error message is shown",
    }
    return [t1, t2]
