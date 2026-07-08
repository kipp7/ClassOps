PYTHON ?= python

.PHONY: install test run docker-build docker-run

install:
	cd backend && $(PYTHON) -m pip install -r requirements.txt

test:
	$(PYTHON) -m compileall backend/app backend/app.py backend/wsgi.py
	cd backend && $(PYTHON) -m pytest -q

run:
	cd backend && $(PYTHON) app.py

docker-build:
	docker build -t classops .

docker-run:
	docker compose up --build
