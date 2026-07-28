FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x worker.sh beat.sh

EXPOSE 5000

CMD ["python", "app.py"]