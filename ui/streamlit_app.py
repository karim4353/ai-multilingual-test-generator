import streamlit as st
import requests, json

API = st.sidebar.text_input('API URL', 'http://localhost:8000')
st.title('AI Multi TestGen - Reviewer UI (demo)')

sample = st.selectbox('Pick sample user story', ['examples/sample_userstories/en/sample_en.json','examples/sample_userstories/fr/sample_fr.json','examples/sample_userstories/pt/sample_pt.json'])
if st.button('Load sample and generate'):
    try:
        with open(sample,'r', encoding='utf-8') as f:
            items = json.load(f)
            story = items[0]['text']
            lang = 'en' if '/en/' in sample else ('fr' if '/fr/' in sample else 'pt')
            resp = requests.post(f"{API}/generate", json={'text': story,'lang':lang})
            data = resp.json()
            st.write('Clarity:', data.get('clarity'))
            for tc in data.get('testcases',[]):
                st.subheader(tc.get('title'))
                with st.form(key=tc.get('id')):
                    given = st.text_area('Given', tc.get('given'))
                    when = st.text_area('When', tc.get('when'))
                    then = st.text_area('Then', tc.get('then'))
                    approved = st.checkbox('Approve')
                    submit = st.form_submit_button('Save')
                    if submit and approved:
                        st.success('Approved (local demo)')
                        st.download_button('Export approved to CSV', data='id,title,given,when,then\n'+tc.get('id')+','+tc.get('title')+','+given+','+when+','+then, file_name='approved_tests.csv')
    except Exception as e:
        st.error(str(e))
