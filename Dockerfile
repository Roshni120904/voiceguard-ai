FROM python:3.11.11-slim
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
COPY data ./data
RUN pip install --no-cache-dir .
EXPOSE 8000
CMD ["uvicorn", "voiceguard.api:app", "--host", "0.0.0.0", "--port", "8000"]
