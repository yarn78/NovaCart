FROM python:3.12-slim AS builder

COPY src/requirements.txt .

RUN pip install --prefix=/install -r requirements.txt



FROM python:3.12-slim

COPY --from=builder /install /usr/local

RUN useradd appuser

WORKDIR /app

COPY src/ .

USER appuser

HEALTHCHECK CMD python -c "import urllib.request as u; u.urlopen('http://localhost:5000/health')"

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]