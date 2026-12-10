.PHONY: check check-docs test

check: check-docs test

test:
	python3 -B -m unittest discover -s tests

check-docs:
	perfect-doc check . --offline --no-banner
