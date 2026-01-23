FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies - completely remove any pinecone packages first, then install fresh
RUN pip install --no-cache-dir --upgrade pip && \
    pip uninstall -y pinecone-client pinecone pinecone-plugin-inference 2>/dev/null || true && \
    pip cache purge 2>/dev/null || true && \
    pip install --no-cache-dir -r requirements.txt && \
    pip uninstall -y pinecone-client 2>/dev/null || true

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
