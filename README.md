# Movie Ticket Booking System

CSCN73010 Software Quality III - Assignment 4

Customers must be at least 13 years old to book tickets. They must request at
least one ticket and cannot book more seats than are available. A successful
booking reduces the number of available seats. A rejected booking leaves the
seat count unchanged.

## Build the package

Use Python 3.10 or later. Run these PowerShell commands from the project root.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install build twine pytest
python -m build
Get-ChildItem dist
python -m twine check --strict dist/*
```

The build creates a source archive (`.tar.gz`) and a wheel (`.whl`) in `dist`.

## Verify the wheel in a clean environment

```powershell
deactivate
python -m venv .wheel-test
.\.wheel-test\Scripts\Activate.ps1
python -m pip install .\dist\movie_booking_system-1.0.0-py3-none-any.whl
python -m pip show movie-booking-system
python -c "import movie_booking; print(movie_booking.__file__)"
deactivate
```

The import path should point to `.wheel-test\Lib\site-packages\movie_booking`.

## Run the tests

Return to the development environment, where pytest is installed.

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install .\dist\movie_booking_system-1.0.0-py3-none-any.whl
python -m pytest tests/acceptance -v
python -m pytest tests -v
```

The first test command runs six acceptance tests. The second runs all eight
tests, including the two starter unit tests.

The [acceptance scenarios](tests/acceptance/acceptance_scenarios.md) describe
two successful bookings and four rejected requests using Given/When/Then.
The [automated tests](tests/acceptance/test_acceptance.py) use the
[application driver](drivers/booking_driver.py) to book tickets and check
the result and remaining seats.
