# /// script
# dependencies = [
#   "rdflib",
# ]
# ///
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import rdflib


def needs_update(output, source_mtime):
    try:
        return output.stat().st_mtime_ns < source_mtime
    except FileNotFoundError:
        return True


parser = argparse.ArgumentParser(description="Generate the website's Brick RDF serializations.")
parser.add_argument("release", nargs="?", help="Full version of the current stable release. Omit to check all versions.")
args = parser.parse_args()

schema = Path("static/schema")
if args.release:
    parts = args.release.split(".")
    if len(parts) != 3 or not all(part.isascii() and part.isdecimal() for part in parts):
        parser.error("release must be a full version number, such as 1.5.0")
    series = ".".join(parts[:2])
    sources = [schema / args.release / "Brick.ttl", schema / series / "Brick.ttl", schema / "Brick.ttl"]
    for source in sources:
        if not source.is_file():
            parser.error(f"missing {source}")
    versioned_turtle = sources[0].read_bytes()
    for alias in sources[1:]:
        if alias.read_bytes() != versioned_turtle:
            parser.error(f"{alias} does not match {sources[0]}")
else:
    sources = sorted(schema.glob("*/Brick.ttl")) + [schema / "Brick.ttl"]

for source in sources:
    source_mtime = source.stat().st_mtime_ns
    formats = [(source.with_suffix(""), "xml"), (source.with_suffix(".jsonld"), "json-ld")]
    pending = [(output, rdf_format) for output, rdf_format in formats if needs_update(output, source_mtime)]
    if not pending:
        continue

    graph = rdflib.Graph().parse(source, format="turtle")
    with TemporaryDirectory(dir=source.parent) as staging:
        for output, rdf_format in pending:
            temporary = Path(staging) / output.name
            graph.serialize(temporary, format=rdf_format)
            if source.stat().st_mtime_ns != source_mtime:
                parser.exit(1, f"{source} changed during generation. Run make again.\n")
            temporary.replace(output)
            print(f"Generated {output} from {source}")
