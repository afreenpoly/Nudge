.PHONY: install lint test build run docker hooks
install:
	python -m pip install -r backend/requirements.txt
	npm --prefix frontend ci
lint:
	python -m ruff check backend
	npm --prefix frontend run lint
test:
	python -m pytest backend/tests --cov=backend.app --cov-fail-under=85
	npm --prefix frontend test -- --run
build:
	npm --prefix frontend run build
run: build
	python -m flask --app backend.app db upgrade
	python -m flask --app backend.app seed
	python -m flask --app backend.app run
docker:
	docker compose up --build
hooks:
	git config --local core.hooksPath .githooks
	git hook run pre-commit
