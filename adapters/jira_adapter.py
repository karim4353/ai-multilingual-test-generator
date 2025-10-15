import os, json
ENV = os.environ
PLACEHOLDER = '$[PLACEHOLDER]'

class JiraAdapter:
    def __init__(self, demo_mode=True):
        self.demo_mode = demo_mode
    def fetch_issues(self):
        if self.demo_mode:
            with open('examples/sample_jira_dump.json', encoding='utf-8') as f:
                return json.load(f)
        # TODO: implement real Jira calls using JIRA_BASE_URL and token from env
        raise NotImplementedError('Real Jira integration not implemented. See docs/jira_integration.md')
    def create_test_case(self, issue_id, test_case):
        if self.demo_mode:
            print(f"[demo] would create test case for {issue_id}: {test_case['title']}")
            return {'status':'created','id':'DEMO-TC-1'}
        # TODO: implement POST to Jira Xray or TestRail
        return {'status':'skipped'}
