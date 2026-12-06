# Recipe book

An introductory Django project for rendering recipes and ingredient quantities. Follow the [view functions](ledger/views.py) into the [templates](ledger/templates) to see how a request becomes a recipe page.

## Run locally

From the repository root on macOS or Linux, use a fresh Python 3.12 environment.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Django==5.2.8
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/recipes/list`.
