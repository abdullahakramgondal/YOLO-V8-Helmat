FROM python:3.10-slim

WORKDIR /code

# System dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Requirements install karo
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Files copy karo
COPY ./app /code/app
COPY best.pt /code/best.pt

# Port
EXPOSE 7860

# Run karo
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]