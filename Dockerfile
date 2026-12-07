FROM python:3.12-slim

# Release label shown by the app; set by the publish workflow.
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION} \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Run as an unprivileged user: the container needs no write access anywhere.
RUN useradd --no-create-home --uid 10001 appuser
USER appuser

EXPOSE 8000

# One worker keeps memory well under the 128m limit set in the compose service.
CMD ["gunicorn", "-w", "1", "--threads", "2", "-b", "0.0.0.0:8000", "app:app"]
