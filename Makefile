# The same checks as the GitHub check: the library checker and the unit tests.
# The browser tests need Playwright, so the checks run in a local .venv.
PYTHON := .venv/bin/python

.PHONY: check
check: .venv/ok
	$(PYTHON) scripts/check_library.py --root patterns
	REQUIRE_BROWSER_TESTS=1 $(PYTHON) -m unittest discover -s tests

.venv/ok: requirements-dev.txt
	python3 -m venv .venv
	$(PYTHON) -m pip install -q -r requirements-dev.txt
	$(PYTHON) -m playwright install --only-shell chromium
	touch $@
