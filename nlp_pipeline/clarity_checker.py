def check_clarity(parsed: dict) -> dict:
    flags = []
    if 'wants' not in parsed['raw'].lower() and 'want' not in parsed['raw'].lower():
        flags.append('Missing explicit intent')
    return {'flags': flags, 'suggestions': ['Ask for example data or success criteria']}
