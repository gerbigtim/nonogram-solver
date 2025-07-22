# Makefile for Nonogram Project

# Variables
DB_CONTAINER := nonogram-solver-db-1
DB_NAME := nonograms
INIT_SQL := database/init.sql
SECRETS_DIR := secrets
DB_USER := $(shell cat $(SECRETS_DIR)/db_user.txt)


.PHONY: up down rebuild reset-db init-db update-schema logs connect

## Start the containers
up:
	docker compose up -d

## Stop and remove containers (but keep volumes)
down:
	docker compose down

## Stop, rebuild containers, and start again
rebuild:
	docker compose down
	docker compose up -d --build

## Destroy everything (containers + volumes) and rebuild fresh
reset-db:
	docker compose down -v
	docker compose up -d --build

## Run init.sql manually inside the running db container
init-db:
	docker exec -i $(DB_CONTAINER) psql -U $(DB_USER) -d $(DB_NAME) < $(INIT_SQL)

## Reapply schema changes from init.sql without destroying data
update-schema: init-db

## Show logs from the database container
logs:
	docker logs -f $(DB_CONTAINER)

## Open an interactive psql shell inside the container
connect:
	docker exec -it $(DB_CONTAINER) psql -U $(DB_USER) -d $(DB_NAME)
