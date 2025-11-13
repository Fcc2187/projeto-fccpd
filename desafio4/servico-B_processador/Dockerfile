FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app_B.py .

EXPOSE 5002

CMD ["python", "app_B.py"]