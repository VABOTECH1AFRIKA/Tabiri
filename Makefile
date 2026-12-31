.PHONY: migrate verify backfill build_gold train predict test

migrate:
	python scripts/migrate.py

verify:
	python scripts/verify_leagues.py

backfill:
	python scripts/backfill.py

build_gold:
	python scripts/build_gold.py

train:
	python scripts/train.py

predict:
	python scripts/predict.py

test:
	python -m pytest

