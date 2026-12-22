FROM python:3.8-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .

# Upgrade pip and install smaller packages first (cached separately)
RUN pip install --no-cache-dir --default-timeout=1000 --retries=10 --upgrade pip
RUN pip install --no-cache-dir --default-timeout=1000 --retries=10 "opencv-python<4.11" flask scikit-learn charset-normalizer
RUN pip install --no-cache-dir --default-timeout=1000 --retries=10 -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]
