from fastapi import FastAPI, HTTPException
from .schemas import GenerateRequest, GenerateResponse, TestCase
from nlp_pipeline.testcase_generator import generate_testcases
from nlp_pipeline.clarity_checker import check_clarity
from prioritization.scorer import load_defects, score_testcase
from adapters.jira_adapter import JiraAdapter

app = FastAPI(title='AI Multi TestGen Starter (demo)')

@app.post('/generate', response_model=GenerateResponse)
def generate(req: GenerateRequest):
    tc = generate_testcases(req.text, req.lang)
    clarity = check_clarity({'raw': req.text})
    # Map dicts into TestCase Pydantic items
    tcs = [TestCase(**t) for t in tc]
    return {'testcases': tcs, 'clarity': clarity}

@app.post('/prioritize')
def prioritize(items: list):
    defects = load_defects()
    out = []
    for it in items:
        sc = score_testcase(it, defects, requirement_id=it.get('requirement_id'))
        out.append({'testcase': it, 'score': sc['score'], 'explanation': sc['explanation']})
    out_sorted = sorted(out, key=lambda x: x['score'], reverse=True)
    return out_sorted

@app.post('/review/{id}/approve')
def approve(id: str, push_to_jira: bool = False):
    if push_to_jira:
        jira = JiraAdapter(demo_mode=True)
        jira.create_test_case(id, {'title':f'Approved {id}'})
    return {'status':'approved','id':id}

@app.get('/traceability/{requirement_id}')
def traceability(requirement_id: str):
    # demo: map requirement to sample testcases and defects
    defects = load_defects()
    return {'requirement_id': requirement_id, 'testcases': [f'TC-{requirement_id}-1'], 'defects': defects.get(requirement_id,0)}
