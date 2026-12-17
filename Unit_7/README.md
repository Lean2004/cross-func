# python_api_tests

API test automation basics using `requests` + `pytest` against the Swagger Petstore API.

Note: this repo originally used Playwright's API-testing feature. Playwright's API testing
is meant for teams already using Playwright for browser automation; for pure API testing,
`requests` is the standard, lightweight choice (also used roughly 18x more than Playwright
on PyPI), so that's what this repo uses instead.

## Setup

```
pip install -r requirements.txt
```

## Run

```
pytest
```
