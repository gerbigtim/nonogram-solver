FROM python:3.12-slim

WORKDIR /app
COPY . .

RUN pip install pipenv

RUN pipenv install --deploy || pipenv install

CMD ["pipenv", "run", "python", "scraper.py"]
