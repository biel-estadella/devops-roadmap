# Etapa 1: Builder (instala dependencias en un directorio aislado)
FROM python:3.12-slim AS builder
WORKDIR /install
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install/deps -r requirements.txt

# Etapa 2: Imagen final ligera y segura
FROM python:3.12-slim
WORKDIR /app

# Crear usuario no-root por seguridad
RUN useradd --create-home --shell /bin/bash appuser

COPY --from=builder /install/deps /usr/local
COPY app.py .

USER appuser
EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
