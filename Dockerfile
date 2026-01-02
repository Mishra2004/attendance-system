# Step 1: Python ka base image lo
FROM python:3.11-slim

# Step 2: Container ke andar ka working folder
WORKDIR /app

# Step 3: requirements.txt copy karo
COPY requirements.txt .

# Step 4: Python packages install karo
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Poora project copy karo
COPY . .

# Step 6: Port open karo
EXPOSE 8000

# Step 7: App start command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
