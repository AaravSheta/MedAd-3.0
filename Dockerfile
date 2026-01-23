FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies - force remove old pinecone-client and install new pinecone
RUN pip install --no-cache-dir --upgrade pip && \
    pip uninstall -y pinecone-client pinecone 2>/dev/null || true && \
    pip install --no-cache-dir pinecone==5.0.0 && \
    pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create instance directory for SQLite database
RUN mkdir -p instance

# Expose port 7860 (Hugging Face Spaces default)
EXPOSE 7860

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PORT=7860

# Run the application
CMD ["python", "app.py"]
