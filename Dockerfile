FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python manage.py collectstatic --noinput
ENV DEBUG=0
CMD python manage.py migrate && \
    (python manage.py createsuperuser --noinput || true) && \
    gunicorn config.wsgi --bind 0.0.0.0:${PORT:-8000}