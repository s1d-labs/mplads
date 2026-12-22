from parse import body, live_ids, record_id, rows


def test_rows_string():
    assert rows({"a": '[{"Sno": 1, "WORK_RECOMMENDATION_DTL_ID": 7}, {"total": 2}]'}) == [{"Sno": 1, "WORK_RECOMMENDATION_DTL_ID": 7}]


def test_rows_empty():
    assert rows({}) == [] and rows({"a": []}) == []


def test_ids():
    assert body(11, 2, 5, "Works Sanctioned")["combo"] == "11,0,0,2,5"
    assert record_id("ls17", 11, "Works Sanctioned", {"Sno": 3, "WORK_RECOMMENDATION_DTL_ID": 9}) == "ls17-11-works-9-3"


def test_live_ids():
    pay = lambda sno, amt: {"Sno": sno, "WORK_RECOMMENDATION_DTL_ID": 9, "VENDOR_ID": 4, "EXPENDITURE_DATE": "03-Nov-2026", "FUND_DISBURSED_AMT": amt}
    a, b, c = pay(1, 10.0), pay(2, 20.0), pay(3, 10.0)
    got = live_ids("ls18", 11, "Expenditure on Completed", [a, b, c])
    assert got == ["ls18-11-expenditure-on-9-4-03-Nov-2026-10.0", "ls18-11-expenditure-on-9-4-03-Nov-2026-20.0", "ls18-11-expenditure-on-9-4-03-Nov-2026-10.0-x2"]
    assert set(live_ids("ls18", 11, "Expenditure on Completed", [c, b, a])) == set(got)     # another order, the same ids
    assert live_ids("ls18", 11, "Works Sanctioned", [{"Sno": 5, "WORK_RECOMMENDATION_DTL_ID": 9}]) == ["ls18-11-works-sanctioned-9"]
