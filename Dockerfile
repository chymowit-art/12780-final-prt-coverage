FROM python:3.12-slim

COPY requirements.txt /tmp/requirements.txt

RUN pip install --no-cache-dir -r /tmp/requirements.txt

WORKDIR /workspace

COPY . .

EXPOSE 8000

# Create the database and load the starter facts, then serve on all interfaces
CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]