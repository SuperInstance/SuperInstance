import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from check_installs import commands, problem, scrub  # noqa: E402


def names(text):
    return [(r, n) for _, r, n in commands(text)]


def test_finds_what_a_reader_would_run():
    assert names("cargo install --locked pincher") == [("cargo", "pincher")]
    assert names("`npx create-character`") == [("npm", "create-character")]
    assert names("npm install -g @superinstance/a @superinstance/b") == [("npm", "@superinstance/a"), ("npm", "@superinstance/b")]
    assert names("pip install 'plato-sdk'") == [("pip", "plato-sdk")]
    assert names("pip install httpx plato-sdk") == [("pip", "httpx"), ("pip", "plato-sdk")]


def test_leaves_sources_of_our_own_alone():
    assert not names("cargo install --git https://github.com/SuperInstance/pincher pincher-cli")
    assert not names("npm install SuperInstance/tminus-client")
    assert not names("pip install git+https://github.com/SuperInstance/SmartCRDT")
    assert not names("pip install -e . && npm install\n\nThen pip install -r requirements.txt")


def test_a_strangers_package_is_refused_even_in_history():
    assert "unrelated" in problem("cargo", "pincher", history=True)
    assert problem("npm", "create-character") and not problem("npm", "create-character", history=True)
    assert not problem("cargo", "fluxvm")


def test_scrub_keeps_the_description_and_drops_the_command():
    assert scrub("Build agents. Any armor. pip install plato-sdk") == "Build agents. Any armor"
    assert scrub("Join the fleet. ⛵ npx @superinstance/plato-agent-connect") == "Join the fleet"
    assert scrub("Search — pip install si-superinstance") == "Search — pip install si-superinstance"
