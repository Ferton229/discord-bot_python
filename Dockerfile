FROM python:3.11-slim

WORKDIR /app

COPY requirments.txt .

RUN pip install --no-chache-dir -r requirments.txt

COPY . .

CMD ["python","main.py"]