# Build an Analytics API using FastAPI + Time-series Postgres

Own your data pipeline! 

Start by building an Analytics API service with Python, FastAPI, and Time-series Postgres with TimescaleDB



## Docker

- `docker build -t analytics-api -f Dockerfile.web .`
- `docker run analytics-api `

becomes

- `docker compose up --watch`
- `docker compose down` or `docker compose down -v` (to remove volumes)
- `docker compose run app /bin/bash` or `docker compose run app python` 


## venv
python3 -m venv venv
source venv/bin/activate
pip install pip --upgrade

## installation

- <https://fastapi.tiangolo.com/#installation>
- <https://docs.gunicorn.org/en/latest/install.html>
- <https://sqlmodel.tiangolo.com/#requirements>
- <https://pypi.org/project/timescaledb/>

## run
```bash
fastapi dev main.py
uvicorn main:app --reload
```
docker build -t analytics-api -f Dockerfile .

### Stops everything, then removes the containers so you start fresh.
```bash
docker stop $(docker ps -q) && docker rm $(docker ps -aq)
```

docker compose run app /bin/bash
docker compose run app python