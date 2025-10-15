#!/usr/bin/env bash
set -e
ROOT=$(pwd)
python3 -m venv .venv || true
source .venv/bin/activate
pip install --upgrade pip
pip install -r service/requirements.txt -r ui/requirements.txt
# start service
echo 'Starting FastAPI service at http://localhost:8000'
nohup uvicorn service.main:app --reload --port 8000 > out/service.log 2>&1 &
sleep 1
# start UI
echo 'Starting Streamlit UI at http://localhost:8501'
nohup streamlit run ui/streamlit_app.py > out/ui.log 2>&1 &
sleep 1
echo 'Demo started.'
echo 'Service: http://localhost:8000'
echo 'UI: http://localhost:8501'
echo 'Example curl to call generate:'
echo "curl -X POST \"http://localhost:8000/generate\" -H \"Content-Type: application/json\" -d '{\"text\":\"As a buyer, I want to save items to my wishlist so I can purchase later\", \"lang\":\"en\"}'"
