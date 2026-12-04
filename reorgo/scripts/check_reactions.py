"""Check every reaction file against reaction.schema.yaml and vocabulary.yaml.

Run it from reorgo/, in the project's env:

    python scripts/check_reactions.py              # all of data/reactions/
    python scripts/check_reactions.py data/reactions/sn2.yaml data/reactions/e2.yaml
    python scripts/check_reactions.py --folder ../research/reorgo-01/reactions/v1

The reaction files are in data/reactions/, and the schema and vocabulary in
data/. Their earlier versions are in research/reorgo-01/reactions/. Related
ids are resolved within --folder.

It checks each file against the JSON Schema, with the allowed weeks, areas,
primitives, priorities, relations and via kinds taken from vocabulary.yaml.
Then it makes the checks a schema can't: the id matches the file name, every
related id has a file, and no reaction links to itself. It exits with status 1
if anything is wrong.

compile_reactions.py uses load_reactions() from here, so it never compiles
files that fail these checks.
"""

import argparse
import copy
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

# reorgo/, the project's folder, and its data.
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REACTIONS = DATA / "reactions"
SCHEMA = DATA / "reaction.schema.yaml"
VOCABULARY = DATA / "vocabulary.yaml"

# Each schema definition whose allowed values come from vocabulary.yaml, and
# the vocabulary key that lists them.
VOCABULARY_ENUMS = {
    "week": "weeks",
    "area": "areas",
    "primitive": "primitives",
    "priority": "priorities",
    "relation": "relations",
    "via-kind": "via-kinds",
    "source-match": "source-matches",
}


class StrictLoader(yaml.SafeLoader):
    """A safe YAML loader that rejects duplicate keys.

    PyYAML otherwise keeps the last of two equal keys without a warning, so a
    repeated field would silently replace the first.
    """


def construct_mapping(loader, node, deep=False):
    seen = set()
    for key_node, unused in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate key {key!r}", key_node.start_mark
            )
        seen.add(key)
    return loader.construct_mapping(node, deep=deep)


StrictLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping
)


def load_yaml(path):
    with open(path, encoding="utf-8") as handle:
        return yaml.load(handle, Loader=StrictLoader)


def check_vocabulary(vocab):
    """Return problems with vocabulary.yaml itself."""
    problems = []
    for key in VOCABULARY_ENUMS.values():
        if not vocab.get(key):
            problems.append(f"vocabulary.yaml: '{key}' is missing or empty")
    for area, info in (vocab.get("areas") or {}).items():
        for week in info.get("weeks", []):
            if week not in (vocab.get("weeks") or {}):
                problems.append(
                    f"vocabulary.yaml: area '{area}' has unknown week '{week}'"
                )
    return problems


def build_validator(vocab):
    """Return a validator for the schema, with its enums set from the vocabulary."""
    schema = copy.deepcopy(load_yaml(SCHEMA))
    for definition, key in VOCABULARY_ENUMS.items():
        schema["$defs"][definition]["enum"] = list(vocab[key])
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def location(error):
    """Return where in the file an error is, such as "steps[2].primitives[0]"."""
    parts = []
    for part in error.absolute_path:
        if isinstance(part, int):
            parts.append(f"[{part}]")
        else:
            parts.append(f".{part}" if parts else str(part))
    return "".join(parts) or "(top level)"


def unbalanced_strings(value, where=""):
    """Yield (location, text) for each string whose brackets don't balance.

    In a one-line YAML list, a comma inside parentheses still splits the item,
    so [Pd (on CaCO₃, poisoned)] becomes two strings that each pass the schema.
    Unbalanced brackets are how that shows.
    """
    if isinstance(value, dict):
        for key, item in value.items():
            yield from unbalanced_strings(item, f"{where}.{key}" if where else key)
    elif isinstance(value, list):
        for number, item in enumerate(value):
            yield from unbalanced_strings(item, f"{where}[{number}]")
    elif isinstance(value, str) and (
        value.count("(") != value.count(")") or value.count("[") != value.count("]")
    ):
        yield where, value


def check_file(path, reaction, validator, known_ids):
    """Return a list of problems with one reaction file."""
    problems = [
        f"{path.name}: {location(error)}: {error.message}"
        for error in sorted(
            validator.iter_errors(reaction),
            key=lambda e: list(map(str, e.absolute_path)),
        )
    ]
    if not isinstance(reaction, dict):
        return problems
    if reaction.get("id") != path.stem:
        problems.append(
            f"{path.name}: id '{reaction.get('id')}' doesn't match the file name"
        )
    for number, link in enumerate(reaction.get("related") or []):
        if not isinstance(link, dict) or not isinstance(link.get("id"), str):
            continue
        if link["id"] not in known_ids:
            problems.append(
                f"{path.name}: related[{number}]: '{link['id']}' has no file"
            )
        if link["id"] == reaction.get("id"):
            problems.append(f"{path.name}: related[{number}]: links to itself")
    for where, text in unbalanced_strings(reaction):
        problems.append(
            f"{path.name}: {where}: unbalanced brackets in {text!r}; "
            "quote the item if a comma split it"
        )
    return problems


def load_reactions(paths=None, folder=REACTIONS):
    """Load and check reaction files.

    Return (vocabulary, reactions, problems). With no paths, check every file in
    folder. Related ids are always checked against all of folder.
    """
    vocab = load_yaml(VOCABULARY)
    problems = check_vocabulary(vocab)
    if problems:
        return vocab, [], problems
    validator = build_validator(vocab)
    known_ids = {path.stem for path in Path(folder).glob("*.yaml")}
    paths = (
        sorted(Path(folder).glob("*.yaml"))
        if paths is None
        else [Path(p) for p in paths]
    )
    reactions = []
    for path in paths:
        try:
            reaction = load_yaml(path)
        except (OSError, yaml.YAMLError) as error:
            problems.append(f"{path.name}: can't read it: {error}")
            continue
        problems += check_file(path, reaction, validator, known_ids)
        reactions.append(reaction)
    if not reactions and not problems:
        problems.append(f"no reactions found in {folder}")
    return vocab, reactions, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("files", nargs="*", help="reaction files; default all")
    parser.add_argument(
        "--folder",
        default=REACTIONS,
        type=Path,
        help="folder of reaction files; related ids resolve here (default data/reactions)",
    )
    args = parser.parse_args()
    reactions, problems = load_reactions(args.files or None, args.folder)[1:]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(f"{len(problems)} problems in {len(reactions)} reactions")
    print(f"{len(reactions)} reactions are valid")


if __name__ == "__main__":
    main()
