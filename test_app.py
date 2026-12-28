import pandas as pd
from streamlit.testing.v1 import AppTest
df=pd.read_csv("data/students.csv",dtype=str).fillna("")
p=pd.read_csv("data/subject_passes.csv",dtype=str)
assert df.admission_no.is_unique and not p.duplicated().any()
assert df.status.value_counts().to_dict()=={"PASS":52,"FAIL":17,"UNKNOWN":2}
fail=df[df.status=="FAIL"]
counts=fail.failed_subjects.str.split(";").explode().value_counts().to_dict()
assert counts=={"Quantum Technology":12,"Signals and Systems":7,"Power Electronics":5,"OE-I Elective":3,"Digital Circuits":2,"Power Systems-II":1,"Analog & Digital Circuits Lab":1}, counts
# recompute failures from the sheet transcription
passed={s:set(g.admission_no) for s,g in p.groupby("subject")}
oe=set().union(*[v for s,v in passed.items() if s.startswith("OE:")])
pe=passed["Signals and Systems"]|passed["Electrical Safety and Risk Management"]
core=[s for s in passed if not s.startswith("OE:") and s not in ("Signals and Systems","Electrical Safety and Risk Management")]
for _,r in fail.iterrows():
    a=r.admission_no
    calc={s for s in core if a not in passed[s]}
    if a not in oe: calc.add("OE-I Elective")
    if a not in pe: calc.add("Signals and Systems")
    assert calc==set(r.failed_subjects.split(";")),(a,calc)
assert not set(p.admission_no)&set(df[df.status!="FAIL"].admission_no)
for adm,want in [("24001A0201",">PASS<"),("25005a0210",">PASS<"),("24001A0250","<b>6</b>"),("25005A0211",">FAIL<"),("24001A0213","not found in the result"),("99999A9999","not found")]:
    at=AppTest.from_file("app.py",default_timeout=30).run()
    at.text_input[0].input(adm).run()
    text=" ".join(x.value for x in [*at.markdown,*at.info,*at.warning])
    assert not at.exception and want in text,(adm,want)
print("ALL TESTS PASSED")
