# Week 6: Explicit waits vs implicit waits

Practice page: https://www.selenium.dev/selenium/web/dynamic.html. "Add a box!" adds a red box 1 second later, and "Reveal a new input" shows a hidden input 1 second later.

| File | What it shows |
|---|---|
| `demos/1_no_wait.py` | No wait: `NoSuchElementException` (fails on purpose) |
| `demos/2_implicit_wait.py` | `implicitly_wait(2)` finds the box, but the hidden input is found *instantly* and isn't visible yet: `AssertionError` (fails on purpose) |
| `demos/3_explicit_wait.py` | `WebDriverWait` + `expected_conditions` fixes both |
| `demos/4_sleep_vs_wait.py` | `time.sleep(5)` takes 5 s; `WebDriverWait` takes ~1 s |
| `tests/` | `wait` fixture + 3 passing tests, including Week 5's flaky form test, fixed |

```bash
python demos/1_no_wait.py
pytest -v              # 3 passed
pytest -v --headless
```
