FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование ВСЕГО вашего кода и данных
COPY src/ /app/src/
COPY data/ /app/data/

CMD ["python", "src/main.py"]