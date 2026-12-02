"""Speaker-role tests for turns.py (L67: management mislabelled as analyst).
Run: python3 -m unittest discover -s tools/promise_tracker/tests
Fixtures are short excerpts of cached NSE transcripts (INTELLECT Q1FY27 call 2026-07-31, SFL Q2FY24 call 2023-11-03)."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))
import turns as T  # noqa: E402


def fixture(name):
    with open(os.path.join(HERE, "fixtures", name), encoding="utf-8") as f:
        return f.read()


def roles_by_speaker(text):
    ros = T.parse_roster(text)
    out, rep = T.split_turns(text, [r["name"] for r in ros], roster=ros)
    by = {}
    for t in out:
        by.setdefault(t["speaker"], set()).add(t["role"])
    return ros, out, rep, by


class TestRosterParsing(unittest.TestCase):
    def test_intellect_intro_sentences(self):
        ros = T.parse_roster(fixture("intellect_2026-07-31_excerpt.txt"))
        names = {r["name"]: r["role"] for r in ros}
        for n in ("Arun Jain", "Manish Maakan", "Rajesh Saxena", "Banesh Prabhu", "Vasudha Subramaniam",
                  "Vikas Misra", "Deepak Dastrala"):
            self.assertIn(n, names)
        self.assertIn("Chairman", names["Arun Jain"])
        self.assertIn("CFO", names["Vasudha Subramaniam"])
        self.assertNotIn("Praveen Malik", names)   # the host is not on the management roster

    def test_name_only_intro_list(self):
        txt = ("Moderator: welcome\nPraveen Malik: Greetings and welcome. We have with us today Mr Arun Jain,\n"
               "Mr Manish Maakan, Mr Rajesh Saxena and Ms Vasudha Subramaniam. Mr Arun Jain will brief you.\n")
        names = [r["name"] for r in T.parse_roster(txt)]
        self.assertEqual(names[:4], ["Arun Jain", "Manish Maakan", "Rajesh Saxena", "Vasudha Subramaniam"])

    def test_header_block_multiline_and_double_dash(self):
        txt = ("MANAGEMENT: MR. RAHUL GAUTAM – EXECUTIVE CHAIRMAN –\n            SHEELA FOAM LIMITED\n"
               "            MR. TUSHAAR GAUTAM -- MANAGING DIRECTOR –\n            SHEELA FOAM LIMITED\n"
               "            MR. AMIT KUMAR GUPTA – GROUP CHIEF FINANCIAL\n            OFFICER – SHEELA FOAM LIMITED\n\n"
               "MODERATOR:   MR. DEVANSHU BANSAL -- EMKAY GLOBAL\n")
        ros = T.parse_roster(txt)
        self.assertEqual([r["name"] for r in ros], ["Rahul Gautam", "Tushaar Gautam", "Amit Kumar Gupta"])
        self.assertEqual(ros[1]["role"], "Managing Director")

    def test_participants_header_titles(self):
        txt = ("Participants:\nMr. Bhanu Chopra, Chairman & Managing Director\nMs. Jane Roe, CEO – Payments\n"
               "Mr. Divik Anand, Head – Investor Relations\n\n\nModerator: Good day.\n")
        ros = {r["name"]: r["role"] for r in T.parse_roster(txt)}
        self.assertEqual(set(ros), {"Bhanu Chopra", "Jane Roe", "Divik Anand"})
        self.assertTrue(T.IR_RX.search(ros["Divik Anand"]))

    def test_broker_host_not_on_roster(self):
        txt = ("Moderator: Ladies and gentlemen, welcome. I now hand over to Mr. Siddhartha Bera, Head of Research "
               "from Nomura Securities. Thank you.\n")
        self.assertEqual(T.parse_roster(txt), [])

    def test_analyst_with_shared_surname_is_not_management(self):
        self.assertIsNone(T.name_match("Rahul Jain", ["Arun Jain"])[0])
        self.assertEqual(T.name_match("Manish Makan", ["Manish Maakan"])[0], "Manish Maakan")
        self.assertEqual(T.name_match("Vasudha", ["Vasudha Subramaniam"])[0], "Vasudha Subramaniam")


class TestRoles(unittest.TestCase):
    def test_intellect_cmd_is_management_and_ir_host_is_host(self):
        ros, out, rep, by = roles_by_speaker(fixture("intellect_2026-07-31_excerpt.txt"))
        self.assertEqual(by["Arun Jain"], {"management"})
        self.assertTrue(rep["Arun Jain"]["basis"].startswith("roster"))
        for n in ("Manish Maakan", "Vasudha Subramaniam", "Vikas Misra"):
            self.assertEqual(by[n], {"management"}, n)
        self.assertEqual(by["Praveen Malik"], {"host"})
        self.assertEqual(by["Rucheeta Kadge"], {"analyst"})
        # the answers point back at the analyst's question
        arun = [t for t in out if t["speaker"] == "Arun Jain"][0]
        self.assertEqual(out[arun["question_i"]]["speaker"], "Rucheeta Kadge")

    def test_sfl_named_operator_broker_host_and_cover_junk(self):
        ros, out, rep, by = roles_by_speaker(fixture("sfl_2023-11-03_excerpt.txt"))
        self.assertEqual(by["Ronald"], {"moderator"})
        self.assertEqual(by["Siddhartha"], {"host"})
        self.assertEqual(by["Amit Kumar Gupta"], {"management"})   # 'I welcome you all' must not make the CFO a host
        self.assertEqual(by["Ritesh Shah"], {"analyst"})
        self.assertFalse(any("Date" in lab or lab.lower() == "sub" for lab in rep))  # cover-letter signature junk

    def test_roster_beats_announcement_and_ir_title_is_host(self):
        txt = ("Moderator: Thank you. The first question is from the line of Arun Jain from Alpha Capital.\n"
               "Arun Jain: Yes, we expect margins of 20% next year and our order book supports that view.\n"
               "Divik Anand: Thank you. Next question please.\n")
        ros = [{"name": "Arun Jain", "role": "Chairman"}, {"name": "Divik Anand", "role": "Head – Investor Relations"}]
        out, rep = T.split_turns(txt, [r["name"] for r in ros], roster=ros)
        self.assertEqual(rep["Arun Jain"]["role"], "management")
        self.assertEqual(rep["Divik Anand"]["role"], "host")

    def test_tied_vote_uses_position(self):
        txt = ("Moderator: Ladies and gentlemen, welcome. We will now begin the question-and-answer session. "
               "The first question is from the line of Ravi Rao from Beta Securities.\n"
               "Ravi Rao: What is the capex plan for next year? And how do you see margins?\n"
               "Sunil Kumar: Sure.\n"
               "Ravi Rao: Could you also give the debt number?\n"
               "Sunil Kumar: Okay, sure.\n"
               "Ravi Rao: Can you split it by segment?\n"
               "Sunil Kumar: Right.\n")
        out, rep = T.split_turns(txt, [])
        self.assertEqual(rep["Ravi Rao"]["role"], "analyst")
        self.assertEqual(rep["Sunil Kumar"]["role"], "management")
        self.assertIn("tie", rep["Sunil Kumar"]["basis"])


if __name__ == "__main__":
    unittest.main()
