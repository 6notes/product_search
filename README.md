# product-search

## Summary

This app allows users to search a list of 20 champions based on name/description
and category/tag filters.

## Demo

https://github.com/user-attachments/assets/eb0a875e-7e74-46a3-a1a7-bdd33ba2120a

## Setup

- Using Python 3.13.5 and Pip 25.1.1
  - You can check your Python version with `python --version`
  - You can check your Pip version with `pip --version`
- Create a virtual environment (venv) to keep global Python clean then activate
  venv then install required packages then make migrations then do migrations
  then run server
  - `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && python manage.py makemigrations && python manage.py migrate && python manage.py runserver`
- Search page can be viewed here: `http://127.0.0.1:8000/champions/search`

## Commands

- Start the project locally
  - `python manage.py runserver`
- Virtual environment
  - Activate: `source .venv/bin/activate`
  - Deactivate: `deactivate`

<details>
<summary>

## Assumptions

</summary>

- I'm assuming champions only have 1 category and that users would only want to
  search a single category
- The search results page assumes that results are not too lengthy/large;
  otherwise I think pagination would make sense so that users aren't overwhelmed
  by large search results
- I'm assuming that the people testing out my app are on a relatively recent
  version MacOS, I'm on Sonoma 14.4.
- When I tried running it locally, I was still logged in when I went into the
  admin site
- I think in practice you wouldn't put the database into version control but I'm
  doing it here so that the user doesn't have to manually create another 20
  champions

</details>
