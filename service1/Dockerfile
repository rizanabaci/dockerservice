FROM python:3.11-slim
WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN apt-get update && \
    apt-get install -y netcat-traditional supervisor && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*
RUN chmod +x start_daphne.sh

RUN adduser --disabled-password --gecos '' django

RUN chown -R django:django /app && \
    mkdir -p /var/log/supervisor && \
    chown -R django:django /var/log/supervisor

COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
USER django

EXPOSE 8002

CMD ["bash", "start_daphne.sh"]
