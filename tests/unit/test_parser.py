from nlp_pipeline.parser import parse_user_story

def test_parse_en():
    p = parse_user_story('As a buyer, I want to save items to my wishlist so I can purchase later')
    assert 'buyer' in p['actor'] or 'user' in p['actor']

