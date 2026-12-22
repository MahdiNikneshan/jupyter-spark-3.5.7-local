.PHONY: up down check

up:
	docker compose up --build -d

check:
	docker compose exec jupyter python3 /work/spark_check.py

down:
	docker compose down
