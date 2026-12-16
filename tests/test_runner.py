def test_resume():
    from payout.runner import resume
    assert resume() is None
