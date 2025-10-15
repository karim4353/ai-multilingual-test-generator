import re
from typing import Dict, List

# Simple rule-based multilingual parser to extract actor, goal, acceptance
LANG_TEMPLATES = {
    'en': {'given':'Given','when':'When','then':'Then'},
    'fr': {'given':'Étant donné','when':'Quand','then':'Alors'},
    'pt': {'given':'Étant dado','when':'Quando','then':'Então'}
}

def parse_user_story(text: str) -> Dict:
    # very lightweight parsing: try to find 'As a X' patterns
    actor = None
    m = re.search(r'As a ([\w\s-]+),?', text, flags=re.I)
    if m:
        actor = m.group(1).strip()
    else:
        # FR/PT heuristics
        m2 = re.search(r'En tant qu[ei]|Como ([\w\s-]+),?', text, flags=re.I)
        if m2:
            actor = m2.group(1).strip()
    # action: first verb phrase after comma
    action = None
    parts = re.split(r'\.|,', text)
    if len(parts)>0:
        action = parts[0]
    return {'actor': actor or 'user', 'action': action or text, 'raw': text}
