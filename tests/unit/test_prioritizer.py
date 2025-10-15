from prioritization.scorer import load_defects, score_testcase

def test_score():
    defects = load_defects()
    s = score_testcase({'when':'do X'}, defects, requirement_id='US-001')
    assert 'score' in s
