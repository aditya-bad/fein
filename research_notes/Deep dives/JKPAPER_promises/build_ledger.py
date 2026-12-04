"""JKPAPER promise ledger: hand-built rows; this script checks every quote/evidence snippet verbatim
against the local text files, finds the PDF page, and writes promises.csv.
usage: python3 -I ledger.py DOCS_DIR OUT_CSV
"""
import csv, re, sys

DOCS, OUT = sys.argv[1], sys.argv[2]

SRC = {  # key -> (file, label, url)
    "tr_may18": ("tr_may18.txt", "Transcript Q4 FY18 call 16-May-2018", "https://www.jkpaper.com/pdf/transcript-of-conference-call/jkpaper-q4fy18-concall-transcript-may16-2018.pdf"),
    "tr_nov18": ("tr_nov18.txt", "Transcript Q2 FY19 call 14-Nov-2018", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Transcript-of-Conference-call-dt-14-Nov-2018.pdf"),
    "min_nov20": ("min_nov20.txt", "Minutes of investor call 06-Nov-2020 (AUM Capital)", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Minutes-of-Investors-meeting-held-on-06.11.2020.pdf"),
    "tr_feb21a": ("tr_feb21a.txt", "Transcript Q3 FY21 call 04-Feb-2021 (Motilal Oswal)", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Transcript-of-Conference-call-dt-4.2.2021.pdf"),
    "tr_feb21b": ("tr_feb21b.txt", "Transcript Emkay conference 18-Feb-2021", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Transcript-of-Conference-Call-dt.-18.02.2021.pdf"),
    "tr_jun21": ("tr_jun21.txt", "Transcript Q4 FY21 call 10-Jun-2021 (Ambit)", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Transcript-of-Conference-Call-dt.-10.06.2021.pdf"),
    "tr_aug21": ("tr_aug21.txt", "Transcript Emkay Confluence 12-Aug-2021", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Transcript-of-Conference-Call-dt.-12.8.2021-1.pdf"),
    "tr_may22": ("tr_may22.txt", "Transcript Q4 FY22 call 18-May-2022 (BSE filing 24-May-2022)", "BSE corporate filing / NSE JKPAPER_24052022151647"),
    "tr_aug22": ("tr_aug22.txt", "Transcript Q1 FY23 call 02-Aug-2022 (BSE filing 06-Aug-2022)", "https://www.jkpaper.com/pdf/transcript-of-conference-call/Transcript_of_Conference_Call_held_on_2.8.2022.pdf"),
    "tr_may23": ("tr_may23.txt", "Transcript Q4 FY23 call 19-May-2023 (filed 24-May-2023)", "https://www.jkpaper.com/pdf/transcript-of-conference-call/TranscriptofInvestorcall24052023.pdf"),
    "tr_may24": ("tr_may24.txt", "Transcript Q4 FY24 call 21-May-2024 (filed 27-May-2024)", "https://www.jkpaper.com/pdf/transcript-of-conference-call/STX_Transcript.pdf"),
    "bm_jul23": ("bm_jul23.txt", "BSE Reg-30 board outcome 24-Jul-2023 (BCTMP)", "BSE Reg-30 24-Jul-2023"),
    "reg30_sep25": ("reg30_sep25.txt", "BSE Reg-30 29-Sep-2025 (BCTMP delay)", "BSE Reg-30 29-Sep-2025"),
    "reg30_mar30": ("reg30_mar30.txt", "BSE Reg-30 30-Mar-2026 (BCTMP delay)", "BSE Reg-30 30-Mar-2026"),
    "reg30_jun26": ("reg30_jun26.txt", "BSE Reg-30 30-Jun-2026 (BCTMP commercial production)", "BSE Reg-30 30-Jun-2026"),
    "proj_feb26": ("proj_feb26.txt", "BSE Reg-30 05-Feb-2026 (hybrid RE project)", "BSE Reg-30 05-Feb-2026"),
    "ar23": ("ar23.txt", "Annual Report FY2022-23 (BSE)", "BSE AR FY23"),
    "ar24": ("ar24.txt", "Annual Report FY2023-24 (BSE)", "BSE AttachHis 68d88172-95f9-4a73-9e83-58099d4713f0.pdf"),
    "ar25": ("ar25.txt", "Annual Report FY2024-25 (BSE)", "BSE AttachHis 780966ca-fc31-4245-a078-4036e0bab228.pdf"),
    "ar26": ("ar26_rev.txt", "Annual Report FY2025-26 revised (BSE 12-Aug-2026)", "BSE AttachLive 5637adf3-f386-46c9-8063-bdebcc6b9ab8.pdf"),
    "ip_may23": ("ip_may23.txt", "Investor presentation May-2023", "BSE/jkpaper.com"),
    "q1fy27_pr": ("q1fy27_pr.txt", "Q1 FY27 press release 27-Jul-2026", "BSE"),
    "fy26_pr": ("fy26_pr.txt", "FY26 results press release May-2026", "BSE"),
}

_cache = {}


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def locate(key, snippet):
    f = SRC[key][0]
    if f not in _cache:
        raw = open(f"{DOCS}/{f}", errors="replace").read()
        pages = raw.split("\f")
        _cache[f] = [norm(p) for p in pages]
    sn = norm(snippet)
    for i, p in enumerate(_cache[f], 1):
        if sn in p:
            return i
    # across a page break
    joined = " ".join(_cache[f])
    j = joined.find(sn)
    if j >= 0:
        acc = 0
        for i, p in enumerate(_cache[f], 1):
            acc += len(p) + 1
            if acc > j:
                return i
    return None


# promise rows: id, date, src, speaker, quote, category, metric, target, deadline, type,
#               score, on_time, outcome, evidence[(src, snippet)] , outcome_source_note, confidence, notes
R = []


def P(**k):
    R.append(k)


# ---------------- 2018 ----------------
P(id="JKP-01", date="2018-05-16", src="tr_may18", speaker="A.S. Mehta (President)",
  quote="Rs.1450 Crores is the project announced", category="capex",
  metric="Songadh packaging-board + pulp-mill project cost", target="Rs 1,450 cr", deadline="project completion",
  type="direct_guidance", score="missed", on_time="n/a",
  outcome="Final cost ~Rs 1,940-2,000 cr (+34-38%); scope grew (board machine 1.5 -> 1.7 lakh t; 1.6 lakh t pulp mill)",
  evidence=[("tr_jun21", "this project is of whatever Rs. 1940 crore project"), ("tr_may22", "just after a expansion of Rs. 2000 Crores")],
  confidence="verified", notes="Speaker of the 1,450 line is Ashok Gupta (VP F&A) in the transcript; cost overrun partly scope.")
R[-1]["speaker"] = "Ashok Gupta (VP Finance & Accounts)"
P(id="JKP-02", date="2018-05-16", src="tr_may18", speaker="A.S. Mehta (President)",
  quote="we should be somewhere around 80% plus in the year first itself", category="volume",
  metric="New packaging-board machine utilisation, first year", target=">=80%", deadline="first year after start (to Jan-2023)",
  type="direct_guidance", score="delivered", on_time="yes",
  outcome="~80% in first 2.5 months, 90%+ by May-2022, ~90% through FY23",
  evidence=[("tr_may22", "for 2.5 months it was close to 80% plus"), ("tr_aug22", "we already achieved 90% of our new board machine")],
  confidence="single-source", notes="Outcome from management's own later calls (no plant-level figure in AR).")
P(id="JKP-03", date="2018-05-16", src="tr_may18", speaker="A.S. Mehta (President)",
  quote="the debt will come down to Rs.800 and by that time the net worth of the company will be not less than Rs.2000 Crores",
  category="debt", metric="Gross debt / net worth in ~2 years", target="debt ~Rs 800 cr; net worth >= Rs 2,000 cr",
  deadline="~FY20 (2 years)", type="direct_guidance", score="partly", on_time="no",
  outcome="Net worth Mar-20 Rs 2,374 cr (met); consolidated borrowings Mar-20 Rs 1,782 cr (not 800 - project + Sirpur debt)",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials")],
  confidence="verified", notes="Borrowings from screener consolidated balance sheet (Mar-20 1,782); net worth from IP May-23 slide 10 = screener 2,365 (+NCI).")
P(id="JKP-04", date="2018-05-16", src="tr_may18", speaker="A.S. Mehta (President)",
  quote="on a longer term scenario I would not think that it will be more than 1.5 or 2 at any point of time",
  category="debt", metric="Net debt / EBITDA ceiling", target="peak <3x; long term <=1.5-2x at any point", deadline="ongoing",
  type="direct_guidance", score="missed", on_time="no",
  outcome="Net debt/EBITDA 3.33x at Mar-21 (net debt 2,244 / EBITDA 673), 2.23x at Mar-22",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials"), ("tr_may22", "Rs. 1122 crores compared to Rs. 673 Crores last year")],
  confidence="verified", notes="COVID year FY21; Kumaraswamy had already flagged 3-4x in Feb-2021.")
P(id="JKP-05", date="2018-05-16", src="tr_may18", speaker="A.S. Mehta (President)",
  quote="Our estimate is that four to six months this should take to restart the mill",
  category="acquisition_integration", metric="Sirpur Paper Mills restart after takeover (01-Aug-2018)", target="restart in 4-6 months",
  deadline="~Feb-2019", type="direct_guidance", score="partly", on_time="no",
  outcome="Mill was started, hit 'many surprises', was shut again for more repair; consistent production only from early Dec-2020",
  evidence=[("tr_feb21b", "So again we shut the plant and did some more repair"), ("tr_feb21a", "we started sometime in beginning of December")],
  confidence="single-source", notes="First restart date not seen in a filing we fetched (FY19/FY20 ARs not read).")
P(id="JKP-06", date="2018-05-16", src="tr_may18", speaker="A.S. Mehta (President)",
  quote="To my mind 75% or 80% if we sources within 200 kilometers that is good enough",
  category="wood_sourcing", metric="Wood sourced within 200 km (Unit JKPM)", target="75-80%", deadline="none stated",
  type="direct_guidance", score="delivered", on_time="n/a",
  outcome="'nearly 100%' / 'almost 100 %' of raw material from local catchment by FY21-FY22",
  evidence=[("tr_jun21", "we continue to source nearly"), ("tr_may22", "within catchment area almost 100 % last year")],
  confidence="single-source", notes="Company-level statement, not plant-specific; management's own claim.")
P(id="JKP-07", date="2018-11-14", src="tr_nov18", speaker="V. Kumaraswamy (CFO)",
  quote="It is better to consider it only for Q1 of next year onwards",
  category="acquisition_integration", metric="Sirpur production start (138,000 t capacity; first full year ~120,000 t)",
  target="production from Q1 FY20", deadline="2019-04-01", type="direct_guidance", score="missed", on_time="no",
  outcome="Consistent production only from Dec-2020 (~20 months late); 121,898 t first reached in FY23",
  evidence=[("tr_feb21a", "we started sometime in beginning of December"), ("ar23", "The plant manufactured 1,21,898 MT")],
  confidence="verified", notes="")
P(id="JKP-08", date="2018-11-14", src="tr_nov18", speaker="A.S. Mehta (President)",
  quote="On top of it we will spend about Rs. 400 to 425 Crores for all the refurbishing",
  category="capex", metric="Sirpur refurbishment spend on top of the IBC settlement", target="Rs 400-425 cr (settlement Rs 371 cr gross / Rs 230 cr NPV)",
  deadline="~24 months", type="direct_guidance", score="missed", on_time="no",
  outcome="Feb-2021: total Sirpur spend 'around Rs 900-950 Cr' incl. acquisition and new power plant -> implied refurbishment ~Rs 530-720 cr (+25-70%)",
  evidence=[("tr_feb21b", "will settle at around Rs 900")], confidence="single-source",
  notes="Range depends on gross (371) vs NPV (230) settlement base; Feb-2021 total includes a new power plant.")
P(id="JKP-09", date="2018-11-14", src="tr_nov18", speaker="A.S. Mehta (President)",
  quote="we will be adding capacity of 1.5-lakh MT in packaging board, so with that capacity coming up in two years",
  category="capacity", metric="Songadh packaging-board capacity on stream", target="+1.5 lakh t in ~2 years", deadline="~Nov-2020",
  type="direct_guidance", score="missed", on_time="no",
  outcome="Commercial production 14-Jan-2022 (~14 months late). Nov-2020: management said the public 'Diwali 2020' date 'was only an deadline given to people' and the internal target was Apr/May-2021",
  evidence=[("tr_may22", "Commercial Production of new packaging board plant started on 14th"), ("min_nov20", "It was only an deadline given to people")],
  confidence="verified", notes="COVID cost ~4 months per management (Feb-2021).")
P(id="JKP-10", date="2018-11-14", src="tr_nov18", speaker="Ashok Gupta (VP Finance & Accounts)",
  quote="it should come down close to less than Rs. 1100 Crores",
  category="debt", metric="Total debt (LT+ST)", target="< Rs 1,100 cr (from 1,210 at Sep-18)", deadline="~Mar-2019",
  type="direct_guidance", score="unverifiable", on_time="n/a",
  outcome="Standalone Mar-19 debt not fetched (FY19 AR not read); consolidated borrowings Mar-19 Rs 1,563 cr include Sirpur and project loans",
  evidence=[], confidence="unverified", notes="")
# ---------------- 2020-21 ----------------
P(id="JKP-11", date="2020-11-06", src="min_nov20", speaker="Management (minutes; A.S. Mehta presenting)",
  quote="we are going to start the plant, sometime in May", category="capacity",
  metric="Songadh packaging-board plant start", target="May-2021", deadline="2021-05-31", type="reaffirmed", score="missed", on_time="no",
  outcome="Commercial production 14-Jan-2022 (~7.5 months late)",
  evidence=[("tr_may22", "Commercial Production of new packaging board plant started on 14th")], confidence="verified",
  notes="Minutes, not verbatim transcript; speaker shown as 'JK Paper Ltd.'")
P(id="JKP-12", date="2020-11-06", src="min_nov20", speaker="Management (minutes; A.S. Mehta presenting)",
  quote="All put together, this project is Rs. 1950 crore", category="capex",
  metric="Songadh project cost (revised)", target="Rs 1,950 cr", deadline="completion", type="direct_guidance", score="delivered", on_time="n/a",
  outcome="~Rs 1,940-2,000 cr", evidence=[("tr_jun21", "this project is of whatever Rs. 1940 crore project"), ("tr_may22", "just after a expansion of Rs. 2000 Crores")],
  confidence="single-source", notes="Delivered against the revised budget; original May-2018 budget was Rs 1,450 cr (JKP-01).")
P(id="JKP-13", date="2020-11-06", src="min_nov20", speaker="Management (minutes; A.S. Mehta presenting)",
  quote="I don't foresee any major CapEx for next 2-3 years", category="capital_allocation",
  metric="No major capex after the Songadh project", target="none for 2-3 years after completion", deadline="~Jan-2024 to Jan-2025",
  type="direct_guidance", score="partly", on_time="n/a",
  outcome="No new paper machine; but Rs ~590 cr corrugated-box acquisitions (Dec-2022, 11 months after start-up) and the Rs 650 cr BCTMP mill (approved Jul-2023, 18 months after)",
  evidence=[("tr_may24", "it was close to Rs. 590"), ("bm_jul23", "The company will invest around Rs. 650 crore")], confidence="verified", notes="")
P(id="JKP-14", date="2020-11-06", src="min_nov20", speaker="Management (minutes; A.S. Mehta presenting)",
  quote="this machinein the second year should be 80-90%", category="volume",
  metric="New board machine utilisation, year 2", target="80-90%", deadline="FY24 (2nd year)", type="direct_guidance", score="delivered", on_time="yes",
  outcome="'right now we have achieved 100% of the installed capacity' (May-2024)",
  evidence=[("tr_may24", "right now we have achieved")], confidence="single-source", notes="")
P(id="JKP-15", date="2021-02-04", src="tr_feb21a", speaker="A.S. Mehta (President & Director)",
  quote="so should cross 75 or close to 80% of the capacity that is our target", category="acquisition_integration",
  metric="Sirpur utilisation", target="75-80%", deadline="2021-03-31", type="direct_guidance", score="partly", on_time="no",
  outcome="~70% in Q4 FY21 (Feb-18 call), 'close to 75% or so' by Aug-2021",
  evidence=[("tr_feb21b", "But Q4 I am expecting close to 70%"), ("tr_aug21", "And Sirpur would")], confidence="single-source", notes="")
P(id="JKP-16", date="2021-02-04", src="tr_feb21a", speaker="V. Kumaraswamy (CFO)",
  quote="the project will get completed by around the mid of this year only 2021", category="capacity",
  metric="Songadh project completion", target="mid-2021", deadline="2021-06-30", type="reaffirmed", score="missed", on_time="no",
  outcome="Commercial production 14-Jan-2022", evidence=[("tr_may22", "Commercial Production of new packaging board plant started on 14th")],
  confidence="verified", notes="")
P(id="JKP-17", date="2021-02-04", src="tr_feb21a", speaker="V. Kumaraswamy (CFO)",
  quote="The total debt levels will be around Rs. 2,500 to 2,600 Cr.", category="debt",
  metric="Peak consolidated gross debt", target="Rs 2,500-2,600 cr", deadline="project completion (FY22)", type="direct_guidance",
  score="missed", on_time="no", outcome="Consolidated borrowings Rs 2,790 cr (Mar-21) and Rs 3,137 cr (Mar-22) (+21% vs top of range)",
  evidence=[], confidence="single-source", notes="Outcome from screener consolidated balance sheet (04-Dec-2026); FY22 AR not read.")
P(id="JKP-18", date="2021-02-04", src="tr_feb21a", speaker="V. Kumaraswamy (CFO)",
  quote="So let us say approximately at the same kind of level", category="debt",
  metric="Consolidated net debt end-FY22 vs Rs 2,320 cr (Dec-20)", target="~Rs 2,320 cr", deadline="2022-03-31", type="direct_guidance",
  score="partly", on_time="yes", outcome="Net debt Rs 2,496 cr at Mar-22 (+7.6%)",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials")], confidence="single-source", notes="")
P(id="JKP-19", date="2021-02-18", src="tr_feb21b", speaker="A.S. Mehta (President & Director)",
  quote="it is likely to be in Q2 so the trials and other things may start sometime in June", category="capacity",
  metric="Songadh board machine start", target="Q2 FY22; trials June-2021", deadline="2021-09-30", type="reaffirmed", score="missed", on_time="no",
  outcome="Commercial production 14-Jan-2022 (one quarter late)", evidence=[("tr_may22", "Commercial Production of new packaging board plant started on 14th")],
  confidence="verified", notes="")
P(id="JKP-20", date="2021-06-10", src="tr_jun21", speaker="A.S. Mehta (President & Director)",
  quote="So 2022 we should have the net debt of Rs. 2700 cr.", category="debt",
  metric="Consolidated net debt (peak)", target="~Rs 2,700 cr (peak 2,700-2,800)", deadline="2022-03-31", type="direct_guidance",
  score="delivered", on_time="yes", outcome="Net debt Rs 2,496 cr at Mar-22 (below guidance)",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials")], confidence="single-source", notes="")
P(id="JKP-21", date="2021-06-10", src="tr_jun21", speaker="A.S. Mehta (President & Director)",
  quote="I think the debt should come down by somewhere around 200-300", category="debt",
  metric="Debt reduction in FY23", target="-Rs 200-300 cr", deadline="2023-03-31", type="direct_guidance", score="delivered", on_time="yes",
  outcome="Net debt 2,496 -> 1,936 (-560); gross borrowings 3,137 -> 2,803 (-334)",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials")], confidence="verified", notes="gross from screener; net from IP May-23")
P(id="JKP-22", date="2021-06-10", src="tr_jun21", speaker="A.S. Mehta (President & Director)",
  quote="But hopeful that in the Q2 by end of Q2", category="capacity",
  metric="First paper from the new Songadh line", target="by end of Q2 FY22", deadline="2021-09-30", type="reaffirmed", score="missed", on_time="no",
  outcome="Commercial production 14-Jan-2022", evidence=[("tr_may22", "Commercial Production of new packaging board plant started on 14th")],
  confidence="verified", notes="")
P(id="JKP-23", date="2021-06-10", src="tr_jun21", speaker="A.S. Mehta (President & Director)",
  quote="in the FY23, I would say FY22-23 when we hit the 90%, I would say that we should be close to – it should add somewhere around Rs. 1000 crore turnover. Around Rs. 1000 crore. And should give additional EBITDA of close to Rs. 200 crores", category="revenue",
  metric="New board line contribution in FY23 at ~90% use", target="~Rs 1,000 cr revenue, ~Rs 200 cr EBITDA", deadline="FY23",
  type="direct_guidance", score="unverifiable", on_time="n/a",
  outcome="Utilisation ~90% met (May-2023 call) but the line's revenue/EBITDA is not disclosed",
  evidence=[("tr_may23", "our new packaging board capacity, which we could utilize up to 90%")], confidence="unverified", notes="")
P(id="JKP-24", date="2021-06-10", src="tr_jun21", speaker="A.S. Mehta (President & Director)",
  quote="our aim is to do it 2022-23 is 100%", category="acquisition_integration",
  metric="Sirpur utilisation", target="100%", deadline="FY23", type="direct_guidance", score="partly", on_time="no",
  outcome="FY23 90% (121,898 t), FY24 94%", evidence=[("ar23", "The plant manufactured 1,21,898 MT"), ("ar24", "has improved from 90% to 94%")],
  confidence="verified", notes="")
P(id="JKP-25", date="2021-06-10", src="tr_jun21", speaker="A.S. Mehta (President & Director)",
  quote="certainly for 3 years no major capex except BCTMP pulp mill if we decide", category="capital_allocation",
  metric="No major capex for 3 years (except BCTMP)", target="none", deadline="~Jun-2024", type="reaffirmed", score="partly", on_time="n/a",
  outcome="BCTMP (the stated exception) approved Jul-2023; Rs ~590 cr acquisitions Dec-2022 and more by May-2024 (~Rs 800 cr total)",
  evidence=[("tr_may24", "it was close to Rs. 590")], confidence="verified", notes="Acquisitions are not capex but are the major capital use the promise was about.")
P(id="JKP-26", date="2021-08-12", src="tr_aug21", speaker="A.S. Mehta (President & Director)",
  quote="in FY22-23, we should be close to 80-85% of the capacity", category="volume",
  metric="New board machine utilisation FY23", target="80-85%", deadline="FY23", type="direct_guidance", score="delivered", on_time="yes",
  outcome="~90% in FY23", evidence=[("tr_may23", "our new packaging board capacity, which we could utilize up to 90%")], confidence="single-source", notes="")
P(id="JKP-27", date="2021-08-12", src="tr_aug21", speaker="A.S. Mehta (President & Director)",
  quote="Sirpur, obviously, we are trying to move towards hundred percent as quickly as possible. Maybe, under the first quarter next year also.", category="acquisition_integration",
  metric="Sirpur utilisation", target="100%", deadline="Q1 FY23 ('maybe under the first quarter next year')", type="direct_guidance",
  score="missed", on_time="no", outcome="80-85% in Q1 FY23; 90% FY23",
  evidence=[("tr_aug22", "Sirpur we have been operating at 80%-85%"), ("ar23", "The plant manufactured 1,21,898 MT")], confidence="verified", notes="")
P(id="JKP-28", date="2021-08-12", src="tr_aug21", speaker="A.S. Mehta (President & Director)",
  quote="It is likely to start sometime in September only", category="pulp_integration",
  metric="New Songadh pulp mill start", target="Sep-2021", deadline="2021-09-30", type="direct_guidance", score="missed", on_time="no",
  outcome="Pulp mill commissioned January 2022", evidence=[("tr_may22", "in-fact we commissioned in the")], confidence="single-source", notes="")
P(id="JKP-29", date="2021-08-12", src="tr_aug21", speaker="A.S. Mehta (President & Director)",
  quote="No no. Why are we talking about the first half of next year? We are targeting in the Q4 of this fiscal year itself.", category="margins",
  metric="New board plant EBITDA break-even (40-50% utilisation)", target="break-even", deadline="Q4 FY22", type="direct_guidance",
  score="delivered", on_time="yes", outcome="Plant ran ~80%+ in its first 2.5 months (Q4 FY22), above management's stated 40-50% break-even (segment EBITDA not disclosed)",
  evidence=[("tr_may22", "for 2.5 months it was close to 80% plus")], confidence="unverified", notes="Inferred from utilisation vs stated break-even.")
P(id="JKP-30", date="2021-08-12", src="tr_aug21", speaker="A.S. Mehta (President & Director)",
  quote="then the turnover should be close to Rs 150-160 crores", category="packaging_business",
  metric="Ludhiana corrugated plant turnover at good utilisation (Rs 150 cr capex)", target="Rs 150-160 cr", deadline="none (at good utilisation)",
  type="direct_guidance", score="missed", on_time="n/a",
  outcome="JKPL Packaging Products (Ludhiana) turnover Rs 15.27 cr FY24, Rs 54.26 cr FY25 (two years after commercial start)",
  evidence=[("ar24", "Statement Containing salient features of the financial statement of Subsidiaries"), ("ar25", "Statement Containing salient features of the financial statement of Subsidiaries")],
  confidence="verified", notes="Conditional promise; scored on the FY25 run-rate (36% of target).")
# ---------------- 2022 ----------------
P(id="JKP-31", date="2022-05-18", src="tr_may22", speaker="A.S. Mehta (President & Director)",
  quote="next 2 to 3 years paper capacity will be this", category="capacity",
  metric="Paper capacity unchanged (761,000 t)", target="no new paper capacity", deadline="FY25", type="direct_guidance", score="delivered", on_time="yes",
  outcome="No new paper/board machine to FY26; BCTMP (pulp) only", evidence=[("ar24", "achieved highest ever sale of 7")], confidence="verified", notes="")
P(id="JKP-32", date="2022-05-18", src="tr_may22", speaker="A.S. Mehta (President & Director)",
  quote="certainly there are some tailwinds and the smaller improvement capex are there which we will do in 2022-23 to achieve that 90% level", category="acquisition_integration",
  metric="Sirpur utilisation via small capex", target="90%", deadline="FY23", type="direct_guidance", score="delivered", on_time="yes",
  outcome="FY23 overall capacity utilisation 90%", evidence=[("ar23", "was 90% with nearly 100% revenues")], confidence="verified", notes="")
P(id="JKP-33", date="2022-05-18", src="tr_may22", speaker="A.S. Mehta (President & Director)",
  quote="the plant we though we will commission sometime in November, December and | hope that there will be some hiccup initially", category="packaging_business",
  metric="Ludhiana corrugated plant trial / commissioning", target="trial Oct-Nov 2022; commission Nov-Dec 2022", deadline="2022-12-31",
  type="direct_guidance", score="partly", on_time="no",
  outcome="Trial production during FY23; commercial production Q2 FY24 (~8 months late; supplier delays)",
  evidence=[("ar23", "Ludhiana started trial production"), ("ar24", "Commercial production of the new line at Ludhiana started in")], confidence="verified", notes="")
P(id="JKP-34", date="2022-05-18", src="tr_may22", speaker="Ashok Gupta (VP Finance & Accounts)",
  quote="That is a loan repayment which will be close to Rs. 300 to 350 Crore", category="debt",
  metric="Annual loan repayment FY23-24", target="Rs 300-350 cr/yr", deadline="FY23-FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="Gross borrowings -334 (FY23), -599 (FY24)", evidence=[("tr_may24", "We did Rs. 600 crore repayment")], confidence="verified",
  notes="borrowings from screener; FY24 repayment also stated in May-2024 call")
P(id="JKP-35", date="2022-05-18", src="tr_may22", speaker="A.S. Mehta (President & Director)",
  quote="now we will try to achieve 100% in time to come", category="volume",
  metric="New board machine to 100%", target="100%", deadline="none stated", type="direct_guidance", score="delivered", on_time="n/a",
  outcome="100% of installed capacity by May-2024", evidence=[("tr_may24", "right now we have achieved")], confidence="single-source", notes="")
P(id="JKP-36", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="no question of any additional CAPEX for at least 2-3 year for the volume", category="capital_allocation",
  metric="No volume capex", target="none for 2-3 years", deadline="~Aug-2025", type="reaffirmed", score="partly", on_time="n/a",
  outcome="No paper/board volume capex; but corrugated-box volume bought for ~Rs 590 cr four months later (Dec-2022) and BCTMP (cost-saving) Rs 650 cr approved Jul-2023",
  evidence=[("tr_may24", "it was close to Rs. 590"), ("bm_jul23", "The company will invest around Rs. 650 crore")], confidence="verified",
  notes="Live dive scored this 'met (narrow)'; we score partly because box capacity is volume.")
P(id="JKP-37", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="There will not be any major borrowing and there will be more repayment to reduce the net debt position", category="debt",
  metric="Net debt trajectory", target="down, no major borrowing", deadline="next couple of years", type="direct_guidance", score="delivered", on_time="yes",
  outcome="Gross borrowings 3,137 (FY22) -> 2,803 -> 2,204 -> 1,885 (FY25); rose to 2,578 in FY26 for BCTMP",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials")], confidence="verified", notes="")
P(id="JKP-38", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="by end of March '23 our target is to reduce the net debt by 2,000 crores I mean to 2,000 crores but I think now we are already achieved this in this quarter", category="debt",
  metric="Consolidated net debt", target="<= Rs 2,000 cr", deadline="2023-03-31", type="reaffirmed", score="delivered", on_time="yes",
  outcome="Net debt Rs 1,936 cr at Mar-23 (~Rs 1,900 cr per May-2023 call)",
  evidence=[("ip_may23", "Focus on Deleveraging Consolidated Financials"), ("tr_may23", "crores of net debt")], confidence="verified",
  notes="Original statement made 'last year' (not found in the transcripts we hold).")
P(id="JKP-39", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="in this fiscal year itself we will start production there", category="packaging_business",
  metric="Ludhiana production start", target="FY23", deadline="2023-03-31", type="reaffirmed", score="partly", on_time="no",
  outcome="Trial production in FY23; commercial production Q2 FY24",
  evidence=[("ar23", "Ludhiana started trial production"), ("ar24", "Commercial production of the new line at Ludhiana started in")], confidence="verified", notes="")
P(id="JKP-40", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="our aspiration is to do 8 lakh tons next year", category="volume",
  metric="Sales volume FY24", target="8.0 lakh t", deadline="FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="7.94 lakh t (99% of target)", evidence=[("ar24", "achieved highest ever sale of 7")], confidence="single-source", notes="'aspiration'")
P(id="JKP-41", date="2022-08-02", src="tr_aug22", speaker="Ashok Gupta (Sr VP Finance & Accounts)",
  quote="The volume should be around to that level", category="volume",
  metric="Sales volume FY23", target="~7.6 lakh t (capacity)", deadline="FY23", type="direct_guidance", score="delivered", on_time="yes",
  outcome="7.76 lakh t", evidence=[("ar24", "Previous Year 7.76 lac Metric Tons")], confidence="single-source", notes="")
P(id="JKP-42", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="going forward our effort will always be to do over 40,000 acres of plantation", category="wood_sourcing",
  metric="New plantation per year", target=">40,000 acres", deadline="each year", type="direct_guidance", score="delivered", on_time="yes",
  outcome="55,700 (FY23), ~81,000 (FY24), 87,840 (FY25), 90,239 acres coverage (FY26)",
  evidence=[("ar23", "55,700 acres"), ("ar24", "around 81,000 acres in the current financial"), ("ar25", "87,840 acres"), ("ar26", "90,239 Acres")],
  confidence="verified", notes="FY26 figure is labelled 'plantation coverage'.")
P(id="JKP-43", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="There is scope to go up at least 90%-95%", category="acquisition_integration",
  metric="Sirpur utilisation", target="90-95%", deadline="none (FY23-24 read)", type="direct_guidance", score="delivered", on_time="n/a",
  outcome="90% FY23, 94% FY24", evidence=[("ar24", "has improved from 90% to 94%")], confidence="verified", notes="")
P(id="JKP-44", date="2022-08-02", src="tr_aug22", speaker="A.S. Mehta (President & Director)",
  quote="every year without any major CAPEX 2%-3%-4% volume we may increase from our existing facilities", category="volume",
  metric="Debottlenecking volume growth", target="+2-4% a year", deadline="each year", type="direct_guidance", score="partly", on_time="n/a",
  outcome="Sales volume +2.3% FY24 (7.94), +1.5% FY25 (8.06), +1.6% FY26 (8.19)",
  evidence=[("ar24", "achieved highest ever sale of 7"), ("ar25", "achieved highest ever sale of 8.06"), ("ar26", "sales volume of 8.19 lac MT")], confidence="verified", notes="")
# ---------------- 2023 ----------------
P(id="JKP-45", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="we should be close to INR7,000 to INR7,500 crores as a topline", category="revenue",
  metric="Consolidated topline FY24 (gross sales basis, as FY23 6,772)", target="Rs 7,000-7,500 cr", deadline="FY24", type="direct_guidance",
  score="delivered", on_time="yes", outcome="Gross sales Rs 7,000.26 cr (bottom of range); net sales Rs 6,594.89 cr",
  evidence=[("ar24", "Gross Sales 7,000.26 6,772.17")], confidence="verified", notes="Met only on the gross basis management uses.")
P(id="JKP-46", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="the corrugation business should give close to INR1,000 crores to INR1,100 crores of turnover", category="packaging_business",
  metric="Corrugated-box business turnover FY24 (full-year consolidation)", target="Rs 1,000-1,100 cr", deadline="FY24", type="direct_guidance",
  score="missed", on_time="no", outcome="Box subsidiaries' turnover Rs ~815 cr (Horizon 672.49 + Securipax 79.85 + Ludhiana 15.27 + Manipal/JKPL Utility 47.09) = -19% vs low end, even with an acquisition added",
  evidence=[("ar24", "Statement Containing salient features of the financial statement of Subsidiaries")], confidence="verified",
  notes="Corrugation is not a reported segment; sum of AOC-1 turnovers (may include inter-company sales).")
P(id="JKP-47", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="EBITDA of INR100 cores to INR120 crores, depending on what kind of a craft paper prices trend remains in the market in coming year", category="packaging_business",
  metric="Corrugated-box EBITDA FY24", target="Rs 100-120 cr (12-16% margin)", deadline="FY24", type="direct_guidance", score="missed", on_time="no",
  outcome="Management: FY24 corrugation EBITDA 'around 10%' (~Rs 80 cr); PBT of the box subsidiaries ~Rs 45 cr",
  evidence=[("tr_may24", "it was a bad year and it was around 10%"), ("ar24", "Statement Containing salient features of the financial statement of Subsidiaries")],
  confidence="verified", notes="")
P(id="JKP-48", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="the margin of '22- '23 will not be there in '23- '24", category="margins",
  metric="FY24 EBITDA margin vs FY23", target="lower than FY23", deadline="FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="EBITDA 1,842.86 / gross 7,000.26 = 26.3% vs 32.3% FY23", evidence=[("ar24", "Gross Sales 7,000.26 6,772.17")], confidence="verified", notes="downside guidance")
P(id="JKP-49", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="hopefully in this year, maybe after the second quarter, we should be operating at 100% at both the facilities", category="volume",
  metric="New board machine and Sirpur utilisation", target="100% at both", deadline="after Q2 FY24", type="direct_guidance", score="partly", on_time="no",
  outcome="Board machine 100% (May-2024); Sirpur 94% for FY24", evidence=[("tr_may24", "right now we have achieved"), ("ar24", "has improved from 90% to 94%")],
  confidence="verified", notes="")
P(id="JKP-50", date="2023-05-19", src="tr_may23", speaker="K.R. Veerappan (CFO)",
  quote="INR500 crores to INR540 crores will be", category="debt",
  metric="FY24 debt repayment (+ prepay high-cost debt)", target="Rs 500-540 cr", deadline="FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="~Rs 600 cr repaid; borrowings 2,803 -> 2,204", evidence=[("tr_may24", "We did Rs. 600 crore repayment")], confidence="verified", notes="")
P(id="JKP-51", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="hopefully in next 2-3 months' time, we should be up and", category="packaging_business",
  metric="Ludhiana plant at a decent level", target="decent production", deadline="~Aug-2023", type="reaffirmed", score="partly", on_time="no",
  outcome="Commercial production Q2 FY24 (on time), but turnover only Rs 15.27 cr FY24 / Rs 54.26 cr FY25",
  evidence=[("ar24", "Commercial production of the new line at Ludhiana started in")], confidence="verified", notes="")
P(id="JKP-52", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="I had given the target that we should have close to INR1,500 crores of the war chest before we do anything", category="capital_allocation",
  metric="Build Rs 1,500 cr treasury before new deployments", target="Rs 1,500 cr first", deadline="before next project", type="direct_guidance",
  score="missed", on_time="no", outcome="Two months later (24-Jul-2023) the board approved the Rs 650 cr BCTMP mill; FY24 also bought Manipal and the last 15% of Horizon/Securipax (Rs ~104 cr)",
  evidence=[("bm_jul23", "The company will invest around Rs. 650 crore"), ("tr_may24", "Rs. 104 crores")], confidence="single-source",
  notes="Treasury size at Mar-24 not checked; scored on sequencing ('before we do anything').")
P(id="JKP-53", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="It should be better than this", category="volume",
  metric="FY24 sales volume vs FY23", target="higher", deadline="FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="7.94 vs 7.76 lakh t (+2.3%)", evidence=[("ar24", "achieved highest ever sale of 7")], confidence="verified", notes="")
P(id="JKP-54", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="No, I am saying that there will be a further pressure", category="costs",
  metric="Wood cost inflation", target="further increase", deadline="FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="Wood cost up ~30-35% in FY24", evidence=[("tr_may24", "it has gone up sharply by close to 30%-35%")], confidence="single-source", notes="adverse forecast")
P(id="JKP-55", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="in one location we are adding capacity. By end of this year itself, there will be some addition", category="packaging_business",
  metric="Corrugated capacity addition at one location", target="~20,000 t", deadline="end FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="Securipax capacity 'enhanced to 42,000 tonnes per annum by the end of 2023-24'",
  evidence=[("ar24", "capacity was enhanced to 42,000 tonnes")], confidence="single-source", notes="Size of the addition not stated in AR.")
P(id="JKP-56", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="Right now it is 60%. So we want to take it to 70%-plus.", category="packaging_business",
  metric="Corrugated plant utilisation", target="70%+ (from 60%)", deadline="none (FY24 read)", type="direct_guidance", score="partly", on_time="n/a",
  outcome="AR24: 65% in FY24; May-2024 call: 'close to 55%-60%'", evidence=[("ar24", "The capacity utilisation went up to 65%"), ("tr_may24", "our utilization is close to 55%-60%")],
  confidence="verified", notes="AR and call disagree (65% vs 55-60%).")
P(id="JKP-57", date="2023-05-19", src="tr_may23", speaker="A.S. Mehta (President & Director)",
  quote="It should not. But there has been a time where it was lower than 20%", category="margins",
  metric="EBITDA margin floor (20-25% 'sustainable')", target=">=20%", deadline="ongoing", type="direct_guidance", score="missed", on_time="no",
  outcome="EBITDA/gross sales 14.6% FY25 (1,036.28/7,120.20), 13.0% FY26 (984.11/7,568.93)",
  evidence=[("ar25", "Gross Sales 7120.20"), ("ar26", "Gross Sales 7,568.93")], confidence="verified", notes="Hedged ('there has been a time')")
P(id="JKP-58", date="2023-05-19", src="ar23", speaker="Board (AR FY23 outlook)",
  quote="We will focus on plantation development in catchment areas and cover about 70,000 acres", category="wood_sourcing",
  metric="Plantation FY24", target="~70,000 acres", deadline="FY24", type="direct_guidance", score="delivered", on_time="yes",
  outcome="~81,000 acres in FY24", evidence=[("ar24", "around 81,000 acres in the current financial")], confidence="verified", notes="AR date = filing Aug-2023; row dated by FY.")
R[-1]["date"] = "2023-08-05"
P(id="JKP-59", date="2023-07-24", src="bm_jul23", speaker="Company (Reg-30, signed CS)",
  quote="The said BCTMP Plant is expected to be operational by 2nd quarter", category="pulp_integration",
  metric="BCTMP 125,000 ADMT plant, Rs ~650 cr", target="operational by Q2 FY26", deadline="2025-09-30", type="direct_guidance", score="missed", on_time="no",
  outcome="Commercial production 30-Jun-2026 (3 quarters late); cost not disclosed",
  evidence=[("reg30_jun26", "its commercial production has commenced from this day")], confidence="verified", notes="")
# ---------------- 2024 ----------------
P(id="JKP-60", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="the coming year is likely to be tougher", category="earnings",
  metric="FY25 vs FY24 profitability", target="worse", deadline="FY25", type="direct_guidance", score="delivered", on_time="yes",
  outcome="FY25 EBITDA 1,036 vs 1,843; PAT 412 vs 1,133", evidence=[("ar25", "Gross Sales 7120.20")], confidence="verified", notes="adverse forecast")
P(id="JKP-61", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="once the capacity is in place next year fiscal year it should be in place", category="pulp_integration",
  metric="BCTMP on stream; ~70% of mechanical pulp in-house", target="FY26", deadline="2026-03-31", type="reaffirmed", score="missed", on_time="no",
  outcome="Commercial production 30-Jun-2026 (Q1 FY27); integration share not yet reported",
  evidence=[("reg30_jun26", "its commercial production has commenced from this day")], confidence="verified", notes="")
P(id="JKP-62", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="See the CAPEX, what we will be doing it should give a return on investment as I said there is something around 15%", category="pulp_integration",
  metric="BCTMP return / saving", target="~15% ROI; $100-150/t vs bought pulp", deadline="after start-up", type="direct_guidance",
  score="not yet due", on_time="n/a", outcome="Plant started 30-Jun-2026; no saving disclosed yet", evidence=[], confidence="n/a", notes="")
P(id="JKP-63", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="minimum 14% to 15% return on investment", category="acquisition_integration",
  metric="Return on projects/acquisitions (~Rs 800 cr in box companies)", target=">=14-15% long run", deadline="long run",
  type="direct_guidance", score="unverifiable", on_time="n/a",
  outcome="Box business not reported separately; FY24 box-subsidiary PBT ~Rs 45 cr on ~Rs 800 cr invested (~6% pre-tax)",
  evidence=[("ar24", "Statement Containing salient features of the financial statement of Subsidiaries")], confidence="unverified", notes="")
P(id="JKP-64", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="whatever is the raw material cost today will remain more or less maybe 5% here or there", category="costs",
  metric="Raw-material cost stability", target="within +/-5%", deadline="FY25", type="direct_guidance", score="missed", on_time="no",
  outcome="AR FY25: 'A significant increase in raw material cost'; outlook cites 'High raw material (wood costs)'",
  evidence=[("ar25", "A significant increase in raw material")], confidence="single-source", notes="Size of increase not quantified in AR.")
P(id="JKP-65", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="JK Paper growth has to be a double digit and double", category="revenue",
  metric="JK Paper growth", target="double-digit plus", deadline="FY25-FY26 read", type="direct_guidance", score="missed", on_time="no",
  outcome="Gross sales +1.7% FY25 (7,120.20), +7.1% FY26 (7,568.93 vs restated 7,064.62)",
  evidence=[("ar25", "Gross Sales 7120.20"), ("ar26", "Gross Sales 7,568.93")], confidence="verified", notes="No metric/horizon stated; read as revenue growth.")
P(id="JKP-66", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="hopefully we should be able to increase production by close to 10% to 15% from the same", category="volume",
  metric="Board machine debottlenecking", target="+10-15% output", deadline="none stated", type="direct_guidance", score="unverifiable", on_time="n/a",
  outcome="Machine-level output not disclosed; company volume +1.5% FY25, +1.6% FY26", evidence=[], confidence="unverified", notes="")
P(id="JKP-67", date="2024-05-21", src="tr_may24", speaker="A.S. Mehta (President & Director)",
  quote="at an appropriate time, as I said that we will further expand our footprints in the packaging industry means the corrugation", category="packaging_business",
  metric="Further expansion in corrugated packaging", target="expand footprint", deadline="'appropriate time'", type="direct_guidance", score="delivered", on_time="n/a",
  outcome="Radhesham Wellpack 60% (Feb-2025); Borkar 72% (Jul-2025) -> 87% (Jun-2026)",
  evidence=[("ar25", "acquired 60% Equity Shares of Radhesham Wellpack")], confidence="verified", notes="Borkar from BSE filings (live dive).")
R[-1]["find"] = "when there is appropriate time, as I said that we will further"
P(id="JKP-68", date="2024-08-07", src="ar24", speaker="Board (AR FY24 Directors' report)",
  quote="Project is expected to be commissioned in next financial year", category="pulp_integration",
  metric="BCTMP commissioning", target="FY26", deadline="2026-03-31", type="reaffirmed", score="missed", on_time="no",
  outcome="30-Jun-2026", evidence=[("reg30_jun26", "its commercial production has commenced from this day")], confidence="verified", notes="")
# ---------------- 2025-26 (filings; no calls) ----------------
P(id="JKP-69", date="2024-12-13", src="ar25", speaker="Board (scheme; restated in AR FY25)",
  quote="expected to be completed within 12 to 18 months", category="corporate_action",
  metric="Composite scheme completion", target="12-18 months from Dec-2024", deadline="2026-06-13", type="direct_guidance", score="delivered", on_time="yes",
  outcome="Scheme effective 15-Mar-2026 (~15 months)", evidence=[], confidence="single-source", notes="Outcome date from live dive [SCH] (BSE 15-Mar-2026).")
P(id="JKP-70", date="2024-12-13", src=None, speaker="Management projections in scheme valuation (BDO, Dec-2024)",
  quote="consolidated JKPL FY26 revenue 7,291.03 / EBITDA 1,204.76", category="revenue",
  metric="FY26 consolidated revenue (projection)", target="Rs 7,291.03 cr", deadline="FY26", type="projection", score="delivered", on_time="yes",
  outcome="Net sales 7,076.03 (-2.9%)", evidence=[("ar26", "Gross Sales 7,568.93 7,064.62 Net Sales 7076.03")], confidence="single-source",
  notes="Projection text read by the live dive from the scanned scheme notice (JKPAPER_live.md s.5); basis (net/gross) not confirmed.")
P(id="JKP-71", date="2024-12-13", src=None, speaker="Management projections in scheme valuation (BDO, Dec-2024)",
  quote="consolidated JKPL FY26 revenue 7,291.03 / EBITDA 1,204.76", category="margins",
  metric="FY26 consolidated EBITDA (projection)", target="Rs 1,204.76 cr", deadline="FY26", type="projection", score="missed", on_time="no",
  outcome="EBITDA 984.11 (-18%)", evidence=[("ar26", "Gross Sales 7,568.93 7,064.62 Net Sales 7076.03")], confidence="single-source",
  notes="Made with 9 months of FY25 known; the swap valuation rested on it.")
P(id="JKP-72", date="2024-12-13", src=None, speaker="Management projections in scheme valuation (BDO, Dec-2024)",
  quote="FY27 7,633.68 / 1,497.12 (19.6%)", category="margins",
  metric="FY27 consolidated EBITDA (projection)", target="Rs 1,497.12 cr", deadline="FY27", type="projection", score="not yet due", on_time="n/a",
  outcome="H1 FY27 EBITDA ~Rs 573 cr (screener operating profit) -> needs ~Rs 925 cr in H2", evidence=[], confidence="n/a", notes="")
P(id="JKP-73", date="2025-08-05", src="ar25", speaker="Board (AR FY25 Directors' report)",
  quote="Project is going on as per the schedule and expected to be commissioned during the second half of financial year 2025-26", category="pulp_integration",
  metric="BCTMP commissioning", target="H2 FY26", deadline="2026-03-31", type="reaffirmed", score="missed", on_time="no",
  outcome="30-Jun-2026. Note 'as per the schedule' while the date had already moved from Q2 FY26 to H2 FY26",
  evidence=[("reg30_jun26", "its commercial production has commenced from this day")], confidence="verified", notes="candour flag")
R[-1]["find"] = "Project is going on as per the schedule and expected to be"
P(id="JKP-74", date="2025-09-29", src="reg30_sep25", speaker="Company (Reg-30, signed CS)",
  quote="which was earlier expected to be commenced by 2nd quarter of FY 2025-26, is now expected to be commissioned by 4tn quarter of F.Y. 2025-26", category="pulp_integration",
  metric="BCTMP commissioning (revised)", target="Q4 FY26", deadline="2026-03-31", type="reaffirmed", score="missed", on_time="no",
  outcome="30-Jun-2026", evidence=[("reg30_jun26", "its commercial production has commenced from this day")], confidence="verified", notes="Reason given: logistics, rainfall")
P(id="JKP-75", date="2026-03-30", src="reg30_mar30", speaker="Company (Reg-30, signed CS)",
  quote="with commercial production now expected to commence in the 1st quarter of FY 2026–27", category="pulp_integration",
  metric="BCTMP commercial production (revised)", target="Q1 FY27", deadline="2026-06-30", type="reaffirmed", score="delivered", on_time="yes",
  outcome="30-Jun-2026 (last day of the quarter)", evidence=[("reg30_jun26", "its commercial production has commenced from this day")], confidence="verified", notes="")
P(id="JKP-76", date="2026-02-05", src="proj_feb26", speaker="Company (Reg-30, signed CS)",
  quote="lt is expected to be commissioned in the third quarter of the FY 2027-28", category="capex",
  metric="Hybrid solar+wind power project, Rs ~500 cr", target="commissioning Q3 FY28", deadline="2027-12-31", type="direct_guidance", score="not yet due",
  on_time="n/a", outcome="", evidence=[], confidence="n/a", notes="")

# --------- checks + output ----------
bad = []
rows = []
for r in R:
    page = None
    if r["src"]:
        page = locate(r["src"], r.get("find", r["quote"]))
        if page is None:
            bad.append((r["id"], "QUOTE", r["src"], r["quote"]))
    ev_out = []
    for (k, sn) in r["evidence"]:
        pg = locate(k, sn)
        if pg is None:
            bad.append((r["id"], "EVID", k, sn))
        ev_out.append(f"{SRC[k][1]} p.{pg}")
    src_label = (SRC[r["src"]][1] + f" p.{page}") if r["src"] else "Scheme notice/BDO valuation (Sep-2025 notice, scanned) via JKPAPER_live.md s.5"
    rows.append({
        "id": r["id"], "date": r["date"], "source_doc": src_label, "source_url": SRC[r["src"]][2] if r["src"] else "BSE scheme filings 13-Dec-2024 / Sep-2025",
        "speaker": r["speaker"], "quote": r["quote"], "category": r["category"], "metric": r["metric"], "target": r["target"],
        "deadline": r["deadline"], "promise_type": r["type"], "score": r["score"], "on_time": r["on_time"],
        "outcome": r["outcome"], "outcome_source": "; ".join(ev_out) if ev_out else "(see notes)",
        "confidence": r["confidence"], "notes": r["notes"]})
if bad:
    for b in bad:
        print("NOT FOUND", b)
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
from collections import Counter
print(len(rows), "rows", Counter(r["score"] for r in rows))
