import json
class ConfluenceAdapter:
    def __init__(self, demo_mode=True):
        self.demo_mode = demo_mode
    def push_report(self, title, html):
        if self.demo_mode:
            with open('examples/sample_confluence_pages.json', 'r+', encoding='utf-8') as f:
                pages = json.load(f)
                pages.append({'id':f'DEMO-{len(pages)+1}','title':title,'content':html})
                f.seek(0); f.truncate(); json.dump(pages,f,indent=2,ensure_ascii=False)
            return {'status':'demo-pushed'}
        raise NotImplementedError('Implement Confluence API calls with proper tokens')
