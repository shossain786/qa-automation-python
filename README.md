# QA Automation with Python

Code for the **Easy AI & Python** YouTube series on test automation: pytest first, then Selenium, CI and Docker.
Every video has its own folder. Clone once, then `cd` into the week you're watching.

| Week | Video | Folder |
|---|---|---|
| 1 | pytest from scratch: your first automated test in 10 minutes | [`week01-first-test`](week01-first-test) |
| 2 | pytest fixtures explained with real test examples | [`week02-fixtures`](week02-fixtures) |
| 3 | Parametrize tests in pytest: stop copy-pasting test cases | [`week03-parametrize`](week03-parametrize) |
| 4 | Reading CSV/JSON test data in Python for data-driven tests | [`week04-test-data`](week04-test-data) |
| 5 | Selenium with Python: setup and first test | [`week05-selenium`](week05-selenium) |
| 6 | Explicit waits vs implicit waits, and why your tests are flaky | [`week06-waits`](week06-waits) |

## Setup (once)

```bash
git clone https://github.com/shossain786/qa-automation-python.git
cd qa-automation-python
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run a week's tests

```bash
cd week01-first-test
pytest -v
```

Every test passes on a clean clone. From Week 5 on you also need Google Chrome installed; Selenium downloads the matching driver by itself.
Week 5+ tests open real Chrome windows; add `--headless` to run them without a window.
