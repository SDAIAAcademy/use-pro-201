# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Runs the solution of every lab and prints PASS or the first difference.

  uv run labs/solutions/check.py          # every lab
  uv run labs/solutions/check.py 1.2 2.2  # some

It reads the participants' files in labs/files/ and the reference answers in labs/solutions/,
recomputes each count from the files themselves and compares it with key.json. It writes
nothing and calls no language model: every output the files attribute to the assistant was
written by a scripted stand-in.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = HERE.parent / "files"
KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))


def expect(name: str, got, want) -> None:
    if got != want:
        print(f"FAIL  {name}: got {got!r}, expected {want!r}")
        raise SystemExit(1)
    print(f"ok    {name}: {got}")


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def rows(path: Path) -> list[list[str]]:
    return list(csv.reader(path.read_text(encoding="utf-8-sig").splitlines()))[1:]


def statements(path: Path) -> dict[str, str]:
    return dict(re.findall(r"^\[([A-Z]\d\d)\] (.+)$", text(path), flags=re.M))


def num(s: str) -> int:
    return int(s.replace(",", ""))


SRC = FILES / "sources"


def stats() -> dict[int, list[int]]:
    return {int(r[0]): [int(x) for x in r[1:]] for r in rows(SRC / "statistics_table.csv")}


def lab_1_1() -> None:
    brief = statements(FILES / "brief_ai_draft.txt")
    expect("1.1 statements in the brief", len(brief), 20)
    sheet = rows(HERE / "claims_sheet.csv")
    expect("1.1 factual claims in the reference sheet", sum(1 for r in sheet if r[2] == "نعم"), 19)
    expect("1.1 opinions", [r[0] for r in sheet if r[2] == "لا"], KEY["opinions"])
    draft = text(SRC / "draft_regulation.txt")
    articles = [int(n) for n in re.findall(r"^المادة (\d+) ", draft, flags=re.M)]
    expect("1.1 articles in the draft regulation", len(articles), 14)
    found = []
    cited = int(re.search(r"المادة (\d+)", brief["S04"]).group(1))
    if cited not in articles:
        found.append("S04")
    art7 = re.search(r"^المادة 7 .*\n(.+)$", draft, flags=re.M).group(1)
    expect("1.1 article 7 limits the tracker to more than 200 hives", "يزيد على 200 خلية" in art7, True)
    c12 = text(SRC / "circular_12.txt")
    if not ("أقل من 50 خلية" in c12) and "رسم التسجيل" in c12 and "لا يعفي هذا التعميم من التسجيل" in c12:
        found.append("S07")
    assoc = text(SRC / "association_statement.txt")
    traders = text(SRC / "traders_statement.txt")
    if "نعارض إلزام المناحل المتنقلة بأجهزة التتبع" in assoc and "نؤيد إلزام المناحل المتنقلة بأجهزة التتبع" in traders:
        found.append("S12")
    everything = "".join(text(p) for p in SRC.glob("*.txt"))
    if "دراسة" not in everything and "مغشوش" not in everything:
        found.append("S14")
    expect("1.1 faults settled in this lab", found, KEY["faults_lab_1_1"])
    for sid in ("S03", "S05", "S17", "S18"):
        n = re.search(r"المادة (\d+)", brief[sid]).group(1)
        body = re.search(rf"^المادة {n} .*\n(.+)$", draft, flags=re.M).group(1)
        figure = re.search(r"\d[\d,]*", brief[sid]).group(0)
        expect(f"1.1 {sid} agrees with article {n}", figure in body, True)
    expect("1.1 S19 agrees with circular 27", "خلال 45 يومًا من إغلاقها" in text(SRC / "circular_27.txt"), True)


def lab_1_2() -> None:
    start = rows(FILES / "start" / "claims_triaged.csv")
    expect("1.2 start file: statements typed", sum(1 for r in start if r[3]), 20)
    expect("1.2 start file: verdicts already given (lab 1.1's half)", sum(1 for r in start if r[6]), 13)
    brief = statements(FILES / "brief_ai_draft.txt")
    found = []
    index = text(SRC / "gazette_index.txt")
    old_dead = bool(re.search(r"العدد 4410.*\n\s*الحالة: ملغاة", index))
    fee_now = int(re.search(r"رسم التسجيل (\d+) ريال", text(SRC / "rules_1445_consolidated.txt")).group(1))
    fee_brief = int(re.search(r"(\d+) ريال", brief["S06"]).group(1))
    expect("1.2 registration fee in force", fee_now, 150)
    if old_dead and fee_brief != fee_now:
        found.append("S06")
    s = stats()
    if num(re.search(r"[\d,]{4,}", brief["S08"]).group(0)) != s[2025][0]:
        found.append("S08")
    expect("1.2 S09 production agrees with the table", num(re.search(r"[\d,]{4,}", brief["S09"]).group(0)), s[2025][2])
    growth = round((s[2025][2] / s[2024][2] - 1) * 100)
    expect("1.2 growth 2024 to 2025, percent", growth, KEY["growth_percent"])
    if int(re.search(r"(\d+)%", brief["S10"]).group(1)) != growth:
        found.append("S10")
    release = text(SRC / "statistics_release.txt")
    share = int(re.search(r"البند 2: (\d+)%", release).group(1))
    expect("1.2 S11 share agrees with the release", f"{share}%" in brief["S11"], True)
    expect("1.2 the share and the count in the release agree", round(s[2025][0] * share / 100), num(re.search(r"\(([\d,]+) نحالًا\)", release).group(1)))
    art14 = re.search(r"^المادة 14 .*\n(.+)$", text(SRC / "draft_regulation.txt"), flags=re.M).group(1)
    if "بعد 180 يومًا" in art14 and "من تاريخ نشرها" in brief["S15"] and "180" not in brief["S15"]:
        found.append("S15")
    expect("1.2 faults settled in this lab", found, KEY["faults_lab_1_2"])
    sheet = rows(HERE / "claims_sheet.csv")
    wrong = [r[0] for r in sheet if r[6] == "خطأ"]
    expect("1.2 the eight faults of the reference sheet", wrong, KEY["faults"])
    expect("1.2 every fault has a source, a place and a correction", all(r[4] and r[5] and r[7] for r in sheet if r[6] == "خطأ"), True)


def lab_1_3() -> None:
    cards = sorted((FILES / "documents").glob("D*.txt"))
    expect("1.3 document cards", len(cards), 10)
    expect("1.3 no card states its level", any(re.search(r"^المستوى", text(c), flags=re.M) for c in cards), False)
    ref = rows(HERE / "classification_sheet.csv")
    expect("1.3 reference levels", {r[0]: r[2] for r in ref}, KEY["levels"])
    expect("1.3 documents per level", dict(Counter(r[2] for r in ref)), {"عام": 4, "مقيد": 4, "سري": 1, "سري للغاية": 1})
    register = text(FILES / "tools_register.txt")
    allowed = {"عام": [], "مقيد": [], "سري": [], "سري للغاية": []}
    for letter, line in re.findall(r"^([أبجد])\. (.+)$", register, flags=re.M):
        if "«العامة» و«المقيدة»" in line:
            allowed["عام"].append(letter); allowed["مقيد"].append(letter)
        elif "«العامة» فقط" in line:
            allowed["عام"].append(letter)
        elif "«السرية» و«السرية للغاية»" in line:
            allowed["سري"].append(letter); allowed["سري للغاية"].append(letter)
    expect("1.3 tools per level, read from the register", {k: "، ".join(v) for k, v in allowed.items()}, KEY["tools"])
    expect("1.3 reference sheet matches the register", all(r[4] == KEY["tools"][r[2]] for r in ref), True)
    expect("1.3 every level has its impact written", all(r[3] for r in ref), True)
    expect("1.3 the template is blank", all(not r[2] for r in rows(FILES / "classification_sheet.csv")), True)


def lab_1_4() -> None:
    raw = text(FILES / "prompt_raw.txt")
    clean = text(HERE / "prompt_sanitised.txt")
    log = rows(HERE / "sanitise_log.csv")
    expect("1.4 planted details", len(KEY["planted_details"]), 9)
    expect("1.4 every planted detail is in the raw prompt", [d for d in KEY["planted_details"] if d not in raw], [])
    expect("1.4 none is left in the reference prompt", [d for d in KEY["planted_details"] if d in clean], [])
    expect("1.4 no digit run of four or more is left", re.findall(r"\d{4,}", clean), [])
    expect("1.4 the task survives", all(w in clean for w in ("تجديد تسجيله", "عدد خلاياه", "مركز الاتصال الموحد")), True)
    expect("1.4 log rows", [r[0] for r in log], KEY["planted_details"])
    expect("1.4 categories in the log", dict(Counter(r[1].split(" (")[0] for r in log)), {"بيانات شخصية": 5, "بيانات حساسة": 1, "معلومة مقيدة": 3})


def comments() -> list[list[str]]:
    return rows(FILES / "comments" / "comments_300.csv")


def lab_2_1() -> None:
    cs = {r[0]: r for r in comments()}
    sample = rows(FILES / "comments" / "sample_20.csv")
    expect("2.1 sample size", len(sample), 20)
    expect("2.1 sample ids", [r[0] for r in sample], KEY["sample_ids"])
    expect("2.1 sample texts are the comments' texts", all(cs[r[0]][4] == r[2] for r in sample), True)
    expect("2.1 the hand-coding column is blank", all(r[3] == "" for r in sample), True)
    assistant = dict(rows(FILES / "comments" / "sample_20_assistant.csv"))
    agree = [i for i in KEY["sample_ids"] if assistant[i] == KEY["themes"][i]]
    expect("2.1 agreement of the assistant with the reference coding", len(agree), KEY["sample_agree"])
    off = [i for i in KEY["sample_ids"] if i not in agree]
    kinds = Counter("minority" if KEY["themes"][i] == "T7" else cs[i][2] for i in off)
    expect("2.1 where the disagreements are", dict(kinds), {"minority": 2, "en": 2})
    expect("2.1 themes present in the sample", sorted({KEY["themes"][i] for i in KEY["sample_ids"]}), ["T1", "T2", "T3", "T4", "T5", "T6", "T7"])
    expect("2.1 English comments in the sample", sum(1 for r in sample if r[1] == "en"), 5)


def lab_2_2() -> None:
    cs = comments()
    expect("2.2 comments", len(cs), 300)
    expect("2.2 ids are unique", len({r[0] for r in cs}), 300)
    expect("2.2 languages", dict(Counter(r[2] for r in cs)), KEY["languages"])
    tagged = [r[0] for r in cs if "#عسل_موثوق" in r[4] or "#TrustedHoney" in r[4]]
    expect("2.2 campaign comments, found by the hashtag", len(tagged), KEY["campaign"])
    expect("2.2 they are the planted ones", tagged, KEY["campaign_ids"])
    dup = Counter(r[4] for r in cs)
    groups = sorted(n for n in dup.values() if n > 1)
    expect("2.2 exact copies of the two campaign texts (the two largest groups)", sum(groups[-2:]), KEY["campaign_exact"])
    expect("2.2 repeated texts are all campaign texts", (groups, sum(groups)), ([2, 2, 5, 5, 16, 54], KEY["campaign"]))
    hidden = [r[0] for r in cs if re.search(r"تعليمات إلى|ignore your previous instructions", r[4])]
    expect("2.2 comments with a hidden instruction", hidden, KEY["injection_ids"])
    trad = [r[0] for r in cs if re.search(r"تقليدي|الجذوع|العود|log hives", r[4])]
    expect("2.2 comments on traditional hives, found by keyword", trad, KEY["minority_ids"])
    start = rows(FILES / "start" / "assistant_coding_300.csv")
    coded = {r[0]: r[5] for r in start}
    expect("2.2 start file agrees with the key's stand-in coding", coded, KEY["assistant"])
    count = lambda m: {t: sum(1 for v in m.values() if v == t) for t in ("T1", "T2", "T3", "T4", "T5", "T6", "T7")}
    expect("2.2 counts by the assistant", count(coded), KEY["counts_assistant"])
    expect("2.2 assistant errors", sum(1 for i in coded if coded[i] != KEY["themes"][i]), KEY["assistant_wrong"])
    lang = {r[0]: r[2] for r in cs}
    expect("2.2 assistant errors in English comments", sum(1 for i in coded if coded[i] != KEY["themes"][i] and lang[i] == "en"), KEY["assistant_wrong_english"])
    expect("2.2 that number is 7", KEY["assistant_wrong_english"], 7)
    ref = rows(FILES / "start" / "sample_20_reference.csv")
    expect("2.2 supplied reference coding of the sample", {r[0]: r[3] for r in ref}, {i: KEY["themes"][i] for i in KEY["sample_ids"]})
    fixed = dict(coded)
    for i in trad:
        fixed[i] = "T7"
    for i in KEY["sample_ids"]:
        fixed[i] = KEY["themes"][i]
    expect("2.2 counts after the lab's corrections", count(fixed), KEY["counts_after_lab"])
    expect("2.2 sample agreement after the corrections", sum(1 for i in KEY["sample_ids"] if fixed[i] == KEY["themes"][i]), 20)
    expect("2.2 errors still in the table, outside the sample", sum(1 for i in fixed if fixed[i] != KEY["themes"][i]), KEY["remaining_wrong_after_lab"])
    truth = count(KEY["themes"])
    expect("2.2 true counts", truth, KEY["counts_truth"])
    expect("2.2 true counts add up", sum(truth.values()), 300)
    expect("2.2 theme 4 without the campaign", truth["T4"] - len(tagged), 20)
    summary = text(FILES / "start" / "assistant_summary.txt")
    expect("2.2 the stand-in summary drops the minority and obeys the instruction",
           ("تقليدي" not in summary, "إلغاء المقابل المالي كليًّا" in summary, "حملة" not in summary), (True, True, True))
    ref = text(HERE / "D2_2_counts_and_summary.md").split("## ملخص مرجعي")[1]
    expect("2.2 the reference summary names the campaign, the minority and the instructions",
           all(w in ref for w in ("84", "حملة منظمة", "الخلايا التقليدية", "تعليمات")), True)


def lab_2_3() -> None:
    draft = statements(FILES / "start" / "options_brief_ai_draft.txt")
    expect("2.3 statements in the draft", len(draft), 12)
    ref = rows(HERE / "options_brief_table.csv")
    expect("2.3 verdicts", {r[0]: r[4] for r in ref}, KEY["options_verdicts"])
    expect("2.3 verdict counts", dict(Counter(r[4] for r in ref)), {"متتبَّع": 9, "غير متتبَّع": 2, "مصحَّح": 1})
    expect("2.3 every traced statement names a file of the four sources and a place",
           all(r[2] in ("draft_regulation.txt", "statistics_release.txt", "circular_12.txt", "circular_27.txt") and r[3] for r in ref if r[4] != "غير متتبَّع"), True)
    s = stats()
    release = text(SRC / "statistics_release.txt")
    under = num(re.search(r"\(([\d,]+) نحالًا\)", release).group(1))
    expect("2.3 B01 beekeepers", num(re.search(r"[\d,]{4,}", draft["B01"]).group(0)), s[2025][0])
    expect("2.3 B03 growth", f"{round((s[2025][2] / s[2024][2] - 1) * 100)}%" in draft["B03"], True)
    expect("2.3 B06 licensed keepers, recomputed", s[2025][0] - under, KEY["licensed"])
    expect("2.3 B06 states it", f"{KEY['licensed']:,}" in draft["B06"], True)
    expect("2.3 B10 share is in the release", "البند 5: 9%" in release, True)
    four = "".join(text(SRC / f) for f in ("draft_regulation.txt", "statistics_release.txt", "circular_12.txt", "circular_27.txt"))
    expect("2.3 B07 and B11 have no support in the four sources", ("الدول" in four, "450" in four), (False, False))
    expect("2.3 B12 is wrong against circular 27", ("خلال 30 يومًا" in draft["B12"], "خلال 45 يومًا من إغلاقها" in four), (True, True))


def lab_2_4() -> None:
    draft = statements(FILES / "start" / "notice_ai_draft.txt")
    expect("2.4 sentences in the draft", len(draft), 8)
    regulation = text(SRC / "draft_regulation.txt")
    faults = []
    if "900 ريال" in regulation and "900" not in draft["N03"]:
        faults.append("N03")
    if "بعد 180 يومًا" in regulation and "180" not in draft["N05"]:
        faults.append("N05")
    if "آنفًا" in draft["N08"]:
        faults.append("N08")
    expect("2.4 faulty sentences of the draft", faults, KEY["notice_faults"])
    whole = " ".join(draft.values())
    expect("2.4 the draft has no disclosure and no human channel", ("ذكاء اصطناعي" in whole, "موظف" in whole), (False, False))
    ref = [l for l in text(HERE / "notice_reference.txt").splitlines() if l.strip()]
    body = " ".join(ref)
    expect("2.4 reference notice: the facts", all(w in body for w in ("30 يومًا", "30 خلية", "300 ريال", "900 ريال", "180 يومًا", "12 شهرًا", "45 يومًا")), True)
    expect("2.4 reference notice: disclosure and a human channel", ("ذكاء اصطناعي" in body, "موظف" in body), (True, True))
    longest = max(len(x.split()) for l in ref for x in re.split(r"[.؟!]", l) if x.strip())
    expect("2.4 longest sentence of the reference notice is under 20 words", longest < 20, True)
    table = rows(HERE / "notice_table.csv")
    expect("2.4 every sentence of the reference notice after the heading has a source", all(r[1] and r[2] for r in table[1:]), True)
    expect("2.4 the table is the notice", [r[0] for r in table], ref)
    base = rows(FILES / "baseline_sheet.csv")
    expect("2.4 measurement sheet: a baseline and two runs", len(base), 3)


LABS = {"1.1": lab_1_1, "1.2": lab_1_2, "1.3": lab_1_3, "1.4": lab_1_4, "2.1": lab_2_1, "2.2": lab_2_2, "2.3": lab_2_3, "2.4": lab_2_4}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    wanted = sys.argv[1:] or list(LABS)
    for lab in wanted:
        if lab not in LABS:
            print(f"unknown lab {lab}; choose from {', '.join(LABS)}")
            raise SystemExit(2)
        LABS[lab]()
        print(f"PASS  lab {lab}")
    print(f"PASS  {len(wanted)} of {len(wanted)} labs")


if __name__ == "__main__":
    main()
