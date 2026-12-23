# Tankobon Flask

Browse the covers of Shonen Jump manga

## Requirements

1. Python 3.15
2. pip
3. Pipenv
4. Flask 3.1

## Usage

Creates a virtual environment, installs dependencies, and updates `Pipfile` and `Pipfile.lock`:
```
pipenv install
```

Activate the virtual environment:
```
pipenv shell
```

Start local development server:
```
set FLASK_APP=src/app.py
set FLASK_ENV=development
flask run
```
