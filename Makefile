.PHONY: test run clean

test:
	PYTHONPATH=. pytest

run:
	python3 -m pipeline.cli run --input data/input/orders.csv --db warehouse.db --metrics data/processed/metrics.json

clean:
	rm -f warehouse.db data/processed/*.json data/quarantine/*.csv
