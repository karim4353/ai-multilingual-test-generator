FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install -r service/requirements.txt
CMD ["uvicorn","service.main:app","--host","0.0.0.0","--port","8000"]
