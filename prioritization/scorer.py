import csv, math

def load_defects(path='examples/sample_defects.csv'):
    d = {}
    with open(path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            d[r['requirement_id']] = int(r['defect_count'])
    return d


def score_testcase(testcase, defects_map, requirement_id=None):
    # simple weighted scoring: defect history + length complexity
    hist = defects_map.get(requirement_id or testcase.get('requirement_id',''), 0)
    complexity = len(testcase.get('when',''))/50.0
    score = hist * 2.0 + complexity
    explanation = {'defect_count': hist, 'complexity': complexity}
    return {'score': round(score,3), 'explanation': explanation}
