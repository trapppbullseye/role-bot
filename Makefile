run:
	python3 role_bot.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile role_bot.py

.PHONY: run test lint
