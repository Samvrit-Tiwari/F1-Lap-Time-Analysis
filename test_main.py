from main import LapTimeAnalysis

sess = LapTimeAnalysis(2026, "UAE", "Race")

def test_ordinal():
    assert sess.ordinal(1) == "1st"
    assert sess.ordinal(2) == "2nd"
    assert sess.ordinal(3) == "3rd"
    assert sess.ordinal(11) == "11th"
    assert sess.ordinal(12) == "12th"
    assert sess.ordinal(13) == "13th"
    assert sess.ordinal(101) == "101st"
    assert sess.ordinal(102) == "102nd"
    assert sess.ordinal(103) == "103rd"