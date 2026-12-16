.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara293 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara293 demo

grafico:
	./bin/ara293 grafico > assets/grafico.svg

serve:
	./bin/ara293 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara293 grafico > /tmp/ara293-grafico-check.svg
	diff assets/grafico.svg /tmp/ara293-grafico-check.svg
	./bin/ara293 demo > /dev/null
	./bin/ara293 analisar exemplo/acolhida.json > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
