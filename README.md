# Bird Log

A local field-observation log for birdwatchers and citizen-science notes, with searchable records and Darwin Core-style CSV export.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/preview.svg" alt="Bird Log animated workflow illustration" width="100%">

## Features

- Stores dated sightings in a local SQLite database.
- Records common name, scientific name, count, location and optional coordinates.
- Filters observations by species or location.
- Exports a Darwin Core-inspired CSV with eventDate and occurrence fields.
- Validates dates, counts and geographic coordinates.

## Quick start

Python 3.10+; no third-party runtime packages.

```bash
python3 main.py add --common-name "Eurasian magpie" --scientific-name "Pica pica" --count 2 --location "City park"
python3 -m unittest discover -s tests -v
```

## Example output

```text
Saved observation #4
Pica pica · 2 individuals · City park
```

## Notes

Species names are entered by the observer; the program does not attempt to identify wildlife or verify taxonomy. Coordinate fields are optional.

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — automated regression tests
- `assets/preview.svg` — animated README illustration

## Contributing

Add regression tests for edge cases, keep the tool dependency-free, and document changes to command syntax or output fields.

## License

MIT. See [LICENSE](LICENSE).
