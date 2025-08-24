FROM python:3.13.5-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ENV DATABASE_URL=postgresql://postgres:postgres@localhost:5432/wallet_db

COPY ./app ./app
COPY alembic.ini .
COPY ./migrations ./migrations
COPY runserver.py .
COPY .env .

EXPOSE 8000

CMD ["python", "runserver.py"]

# CMD [ "ls", "-la" ]
# CMD [ "sleep", "100000" ]