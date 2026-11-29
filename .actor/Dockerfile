FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir 'apify>=2.3,<4'
COPY marketplace/company_dedupe/*.py ./
CMD ["python", "main.py"]
