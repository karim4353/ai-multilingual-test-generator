# AI-Assisted Multilingual Test Scenario Generator for Functional Testing

Quickstart (5-10 min)
1. Unzip the package and `cd` into it.
2. Run `./tools/run_demo.sh` to start the FastAPI service and Streamlit UI with synthetic examples.
3. Open the Streamlit UI (http://localhost:8501) to review generated Given/When/Then test cases in English, French or Portuguese.
4. Edit/approve tests and export to CSV or simulate pushing to Jira/Confluence (demo-mode).
5. Run prioritization and inspect ranked tests with risk explanations.

Safety & placeholders
- No real credentials or secrets are included. Use `.env.example` as a template and supply secrets securely when integrating with real systems.
- All example data is synthetic and anonymized. See `docs/security.md` for guidance on using real Jira/Confluence data securely.

Architecture ASCII
```
[UI Streamlit] <---> [FastAPI service] <---> [Adapters: Jira/Confluence (demo-mode)]
                             |
                         [NLP Pipeline]
                             |
                    [Prioritization & ML models]
                             |
                          [SQLite demo DB]
```
