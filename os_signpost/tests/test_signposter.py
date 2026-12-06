# We currently don't tests whether correct signposts are created, only if the
# API works.

import pytest

from os_signpost import Signposter


@pytest.fixture
def signposter():
    return Signposter("ai.explosion.signposter", Signposter.Category.DynamicTracing)


def test_context_manager(signposter):
    with signposter.use_interval(
        "begin test_context_manager", "end test_context_manager"
    ):
        ()

    with signposter.use_interval(
        "test_context_manager"
    ):
        ()


def test_emit_event(signposter):
    signposter.emit_event("test_emit_event")


def test_interval(signposter):
    end_interval = signposter.begin_interval("end test_interval")
    end_interval("end test_interval")

    end_interval = signposter.begin_interval("end test_interval")
    end_interval()


@pytest.mark.parametrize("begin_public", [False, True])
@pytest.mark.parametrize("end_public", [False, True])
@pytest.mark.parametrize("end_message", [None, "finished café"])
def test_interval_message_privacy(signposter, begin_public, end_public, end_message):
    end_interval = signposter.begin_interval("starting café", public=begin_public)
    end_interval(end_message, public=end_public)


def test_public_begin_private_end_default(signposter):
    end_interval = signposter.begin_interval("begin", public=True)
    end_interval()


@pytest.mark.parametrize("public", [False, True])
def test_context_manager_message_privacy(signposter, public):
    with signposter.use_interval("begin", "end", public=public):
        pass
    with signposter.use_interval("same message", public=public):
        pass
