.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1938 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1938 demo
grafico:
	./bin/ara1938 grafico assets/grafico.svg
serve:
	./bin/ara1938 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1938 grafico /tmp/ara1938-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1938-grafico-check.svg
	./bin/ara1938 demo > /dev/null
	./bin/ara1938 rescue exemplo/leftovers.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
