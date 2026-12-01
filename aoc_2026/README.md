# Advent of Code 2026

This project contains my solutions for the 2026 Advent of Code puzzles.  
It is implemented in Python and uses the `pytest` framework for its unit tests.  
The linter used for coding convention is `pylint`.

```shell
# create venv, activate it and install dependencies
python3 -m venv .venv
./.venv/scripts/activate
pip3 install -r requirements.txt

# run the solution for a single day
python day01/script.py

# run unit tests
pytest                                 # all tests
pytest day01/test_day01.py             # single test

# deactivate the venv
./.venv/scripts/deactivate
```
