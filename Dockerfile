FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY backend/requirements.txt ./requirements.txt
RUN python -m pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY backend/ ./

RUN mkdir -p /data/uploads

ENV HOST=0.0.0.0
ENV PORT=5200
ENV FLASK_DEBUG=false
ENV DATABASE_URL=sqlite:////data/classapp.sqlite3
ENV UPLOAD_FOLDER=/data/uploads

EXPOSE 5200

HEALTHCHECK --interval=30s --timeout=10s --retries=3 --start-period=10s \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5200/health', timeout=5).read()"

CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5200", "wsgi:app"]
