from logic import decide

def test_accredited_with_case():
    assert decide(True, True, False) == "Interview on 20th June"

def test_accredited_without_case():
    assert decide(True, False, False) == "Interview on 2nd July"

def test_waiting_list():
    assert decide(False, True, False) == "Placed on waiting list"

def test_forwarded_4gl():
    assert decide(False, False, True) == "Application photocopied and sent to public authority"

def test_rejected():
    assert decide(False, False, False) == "Rejected"