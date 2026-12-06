HUGO ?= hugo

.PHONY: build-site serializations docs

# Keep the default target and the existing build-site alias for schema releases.
build-site: serializations

serializations:
	uv run scripts/generate-serializations.py $(if $(RELEASE),"$(RELEASE)")

docs:
	$(HUGO) --minify --environment production
