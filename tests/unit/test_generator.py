from nlp_pipeline.testcase_generator import generate_testcases

def test_generate_en():
    t = generate_testcases('As a buyer, I want to save items to my wishlist so I can purchase later','en')
    assert len(t) >= 1
