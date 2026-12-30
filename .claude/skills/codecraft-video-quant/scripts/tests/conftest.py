import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import pytest

from codecraft import facts, glossary, voice

# The channel's glossary is the owner's content and changes with every episode: tests read a fixed one.
glossary.CHANNEL = Path(__file__).parent / "fixtures" / "glossary.json"

# No test may find, or start, the real voice models of the machine it runs on.
voice.HOME = Path(__file__).parent / "no-voice-here"

# Most tests build episodes with no fact check, so the content gate is off for the whole run
# (module-scoped fixtures included) and a test turns it back on with @pytest.mark.facts_gate.
_REAL_BLOCKERS = facts.blockers
facts.blockers = lambda ep_dir: []


def pytest_configure(config):
    config.addinivalue_line("markers", "facts_gate: keep the content-check gate on for this test")


@pytest.fixture(autouse=True)
def _content_gate(request, monkeypatch):
    if "facts_gate" in request.keywords:
        monkeypatch.setattr(facts, "blockers", _REAL_BLOCKERS)
