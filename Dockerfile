FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY web ./web
COPY field ./field
COPY citizen ./citizen
COPY landing ./landing
COPY data/synthetic ./data/synthetic
USER 65534:65534
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
