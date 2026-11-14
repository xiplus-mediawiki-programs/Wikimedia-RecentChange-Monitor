# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TZ=Asia/Taipei \
    HOME=/tmp

# php-cli: strtotime.py (action/autoblacklist.py) and the adminbacklog sender
#          (action/adminbacklog.py, mounted from the host, see compose.yaml)
# php-mysql, php-mbstring: required by the adminbacklog sender
RUN apt-get update \
 && apt-get install -y --no-install-recommends php-cli php-mysql php-mbstring tzdata curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# supercronic runs the scheduled jobs in the "cron" service (deploy/crontab)
ENV SUPERCRONIC_URL=https://github.com/aptible/supercronic/releases/download/v0.2.51/supercronic-linux-amd64 \
    SUPERCRONIC_SHA1SUM=1692066e350a88ff4d7d6474fe3c7a6c41ec5e89
RUN curl -fsSL -o /usr/local/bin/supercronic "$SUPERCRONIC_URL" \
 && echo "${SUPERCRONIC_SHA1SUM}  /usr/local/bin/supercronic" | sha1sum -c - \
 && chmod +x /usr/local/bin/supercronic

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

USER 1000:1000
