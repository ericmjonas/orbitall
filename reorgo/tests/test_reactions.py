"""Checks the reaction files in data/, and that docs/ matches them."""

import shutil

import pytest
from check_reactions import REACTIONS, load_reactions
from check_sources import load_cache
from compile_reactions import DOCS, PAGES, listings, reaction_page


@pytest.fixture(scope="module")
def loaded():
    vocab, reactions, problems = load_reactions()
    assert problems == []
    return vocab, reactions


def test_reaction_files_are_valid(loaded):
    reactions = loaded[1]
    assert len(reactions) == len(list(REACTIONS.glob("*.yaml")))


def test_listings_are_up_to_date(loaded):
    for name, text in listings(*loaded).items():
        assert (DOCS / name).read_text(encoding="utf-8") == text, (
            f"docs/{name} is out of date; run scripts/compile_reactions.py"
        )


def test_reaction_pages_are_up_to_date(loaded):
    vocab, reactions = loaded
    names = {r["id"]: r["name"] for r in reactions}
    cache = load_cache()
    for reaction in reactions:
        page = PAGES / f"{reaction['id']}.md"
        assert page.read_text(encoding="utf-8") == reaction_page(
            reaction, vocab, names, cache
        ), f"{page.name} is out of date; run scripts/compile_reactions.py"
    assert {p.stem for p in PAGES.glob("*.md")} == set(names)


def test_checker_finds_a_wrong_id_and_a_missing_link(tmp_path):
    shutil.copy(REACTIONS / "sn2.yaml", tmp_path / "not-sn2.yaml")
    problems = load_reactions(folder=tmp_path)[2]
    assert any("doesn't match the file name" in p for p in problems)
    assert any("'sn1' has no file" in p for p in problems)


def test_checker_finds_a_duplicate_key(tmp_path):
    text = (REACTIONS / "sn2.yaml").read_text(encoding="utf-8")
    (tmp_path / "sn2.yaml").write_text(text + "priority: core\n", encoding="utf-8")
    problems = load_reactions(folder=tmp_path)[2]
    assert any("duplicate key 'priority'" in p for p in problems)
