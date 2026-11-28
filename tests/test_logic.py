import pytest
from logic import decide

@pytest.mark.parametrize("accredited,case,fourgl,expected", [
    (True,  True,  True,  "Interview on 20th June"),
    (True,  True,  False, "Interview on 20th June"),
    (True,  False, True,  "Interview on 2nd July"),
    (True,  False, False, "Interview on 2nd July"),
    (False, True,  True,  "Placed on waiting list"),
    (False, True,  False, "Placed on waiting list"),
    (False, False, True,  "Application photocopied and sent to public authority"),
    (False, False, False, "Rejected"),
])
def test_all_combinations(accredited, case, fourgl, expected):
    assert decide(accredited, case, fourgl) == expected