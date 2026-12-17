FROM node:24-bookworm-slim AS ui
WORKDIR /ui
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build
FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt backend/
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend/ backend/
COPY --from=ui /ui/dist frontend/dist
RUN mkdir -p instance && chown -R 10001:10001 /app
USER 10001
ENV FLASK_APP=backend.app
CMD ["sh","-c","flask db upgrade && flask seed && exec gunicorn -b 0.0.0.0:${PORT:-8000} --threads 4 'backend.app:create_app()'"]
