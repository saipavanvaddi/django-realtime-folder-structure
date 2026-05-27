help:
	@echo "Available commands:"
	@echo "  setup      Install dependencies and prepare the environment"
	@echo "  run        Start development server"
	@echo "  test       Run Django tests"

setup:
	python -m pip install -r requirements/requirements.txt
	python -m pip install -r requirements/requirements-dev.txt

run:
	python manage.py runserver

test:
	pytest -c tests/pytest.ini
