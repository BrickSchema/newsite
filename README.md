# Brick website

## Build and preview

Install Hugo Extended and Dart Sass. The site builds with Hugo 0.142.0, which GitHub Pages uses, and with Hugo 0.171.0. Run these commands from the repository root.

```sh
git submodule update --init --recursive
make docs
```

The build writes the site to `public/` using the checked-in schema downloads. Run `hugo server` to preview edits locally. If the pinned Hugo binary is outside your path, pass it as `make docs HUGO=/path/to/hugo`.

## Brick releases

- Copy the release's published `Brick.ttl` to `static/schema/<major.minor.patch>/`, `static/schema/<major.minor>/`, and `static/schema/`. The full version path pins the artifact. The other two paths track the release series and the current stable release, respectively.
- With `uv` installed, run `make serializations RELEASE=1.5.0` using the new release's version. This checks the three paths and regenerates each RDF/XML or JSON-LD file that is missing or older than its Turtle source. Run `make serializations` or `make` to check all versions.
- Keep the stable releases in `data/releases.json` in descending version order. The downloads page lists exact versions and uses the first release in each minor series to label its rolling alias. Use full version paths for exact downloads. For the latest stable release, use the published release asset URLs for `with_imports`, `brick_only`, and `with_extensions` when those files are available.
- Run `make docs` and check the downloads section at `/resources/#brick-distribution`.
