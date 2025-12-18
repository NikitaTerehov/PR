FROM python:3.12

RUN mkdir /app

RUN apt-get update && \
    apt-get install -y postgresql-client \

RUN pip install --upgrade pip && pip install --no-cache-dir poetry
COPY pyproject.toml poetry.lock /app/
RUN poetry install --no-root


COPY . /app