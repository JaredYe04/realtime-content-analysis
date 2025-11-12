# Use uv base image with Python 3.12
FROM dockerhub.tezign.com/tekton/astral-sh-uv:0.6-python3.12-bookworm-slim

# Set working directory
WORKDIR /app

RUN apt update && \
    apt install -y libmagic1 && \
    apt clean && \
    rm -rf /var/lib/apt/lists/*

# Copy dependency files
COPY pyproject.toml pyproject.toml
COPY uv.lock uv.lock

# Install Python dependencies using uv
RUN uv sync --frozen --no-cache

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Command to run the application
CMD ["uv", "run", "fastapi", "run", "main.py"]
