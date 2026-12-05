"""Offline tests for tools/governance/votes.py (no network). Run: python3 -I -m pytest tools/governance/tests -q
or python3 -I tools/governance/tests/test_votes.py. Fixtures are tiny excerpts of public BSE filings (SYMPHONY 517385)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import votes  # noqa: E402

FIX = os.path.join(HERE, "fixtures")


def _read(name):
    with open(os.path.join(FIX, name), encoding="utf-8") as f:
        return f.read()


def test_pdf_text_symphony_2025_s186():
    st, rows = votes.parse_pdf_text(_read("symphony_2025_res7.txt"))
    assert st == "ok" and len(rows) == 1
    r = rows[0]
    assert r["res_no"] == 7 and r["category"] == "s186_loans_investments"
    assert r["promoter_interested"] == "no" and r["res_type"] == "Special"
    assert (r["p_held"], r["p_polled"], r["p_for"], r["p_against"]) == (50422182, 50422182, 50422182, 0)
    assert (r["i_held"], r["i_polled"], r["i_for"], r["i_against"]) == (10447775, 9433343, 5344020, 4089323)
    assert (r["ni_held"], r["ni_polled"], r["ni_for"], r["ni_against"]) == (7801443, 2412589, 2410136, 2453)
    assert r["tot_polled"] == 62268144 and r["tot_against"] == 4091776
    assert r["headline_against_pct"] == 6.57
    assert r["np_against_pct"] == 34.54          # L72: 34.5% against net of promoter votes
    assert r["check"] == "ok"


def test_ixbrl_symphony_2025_s186():
    meeting, rows = votes.parse_xbrl(_read("symphony_2025_res7_ixbrl.html"))
    assert len(rows) == 1
    r = rows[0]
    assert r["res_no"] == 7 and r["category"] == "s186_loans_investments" and r["promoter_interested"] == "no"
    assert (r["i_polled"], r["i_against"], r["ni_polled"], r["ni_against"]) == (9433343, 4089323, 2412589, 2453)
    assert r["np_against_pct"] == 34.54 and r["check"] == "ok"


def test_xbrl_2017_promoter_interested():
    meeting, rows = votes.parse_xbrl(_read("symphony_2017_res5.xml"))
    assert meeting.get("TypeOfMeeting") == "AGM" and meeting.get("DateOfMeeting") == "2017-09-08"
    assert len(rows) == 1
    r = rows[0]
    assert r["res_no"] == 5 and r["promoter_interested"] == "yes"
    assert r["category"] == "director_appointment" and r["check"] == "ok"
    assert r["np_against_pct"] is not None and 0 <= r["np_against_pct"] < 5


def test_classify():
    c = votes.classify
    assert c("Approval of material related party transactions with XYZ Ltd") == "related_party"
    assert c("Enhancement of existing limit under Section 186 of the Companies Act, 2013") == "s186_loans_investments"
    assert c("Increase in borrowing limits under Section 180(1)(c)") == "s180_borrowing_charge"
    assert c("Approval of the Scheme of Amalgamation of A Ltd with the Company") == "scheme"
    assert c("Issue of equity shares on preferential basis to promoter group") == "preferential"
    assert c("Approval of remuneration of Mr. A, Managing Director, in excess of limits") == "remuneration"
    assert c("To appoint a director in place of Mr. X who retires by rotation") == "director_appointment"
    assert c("Ratification of remuneration of the Cost Auditors") == "auditor"
    assert c("To receive, consider and adopt the audited financial statements and reports of the auditors") == \
        "accounts_dividend"
    assert c("Alteration of Articles of Association") == "other"
    assert c("Sell, lease or otherwise dispose of the whole of the undertaking") == "asset_sale"
    assert c("Appointment of B S R Associates, LLP as Statutory A u d i t o r s") == "auditor"
    assert c("Ratification for the remuneration payable to the Cost Audiors") == "auditor"


def test_np_against_and_checks():
    r = {"p_polled": 100, "p_for": 100, "p_against": 0, "i_polled": 60, "i_for": 30, "i_against": 30,
         "ni_polled": 40, "ni_for": 30, "ni_against": 10, "tot_polled": 200}
    assert votes.np_against(r) == 40.0
    assert votes.check_row(r) == "ok"
    bad = dict(r, i_for=60)                       # for + against > polled
    assert votes.check_row(bad).startswith("i:")
    assert votes.np_against({"i_polled": 0, "ni_polled": 0, "i_against": 0, "ni_against": 0}) is None


def test_no_text_is_not_parsed():
    assert votes.parse_pdf_text("   \n\f  ") == ("no_text", [])


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
    print("ok")
