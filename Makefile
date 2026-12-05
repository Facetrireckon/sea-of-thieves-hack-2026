.PHONY: test run install

install:
	pip install -e .

test:
	PYTHONPATH=src python -m unittest discover -s tests -v

run:
	python -m sea_of_thieves_hack_2026 --list
# page-a74n-310e01
