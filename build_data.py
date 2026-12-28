import pandas as pd
r=lambda s:["24001A02%02d"%int(x) for x in s.split()]
L="25005A0211"
passed_all=r("1 2 3 4 5 7 9 11 12 14 15 16 20 22 24 26 27 28 29 31 33 34 35 36 37 38 39 40 41 42 43 44 47 48 49 53 54 55 57 58 59 60")+["25005A02%02d"%i for i in range(1,11)]
S={"Power Electronics":r("51 6 8 21 25 56 30 52 19 23 17")+[L],
"Digital Circuits":r("51 56 19 17 30 21 46 6 52 10 8 32 23 25")+[L],
"Power Systems-II":r("10 21 56 8 6 52 23 51 17 46 32 18 30 19 25")+[L],
"Signals and Systems":r("30"),
"Electrical Safety and Risk Management":r("51 6 21 19 8 18 50 10")+[L],
"Power Electronics Lab":r("32 6 8 10 17 18 19 21 23 25 30 46 50 51 52 56")+[L],
"Analog & Digital Circuits Lab":r("6 30 25 46 23 8 18 51 10 32 17 19 52 56 21")+[L],
"Soft Skills":r("46 51 50 25 10 21 56 18 30 23 8 32 19 52 6 17")+[L],
"Tinkering Lab":r("25 19 23 18 30 32 17 46 50 10 51 8 52 56 21 6")+[L],
"Quantum Technology":r("17 32 56 25")+[L],
"Community Service Internship":r("10 50 46 21 51 8 32 19 52 17 30 6 18 25 56 23")+[L],
"OE: Green Buildings":r("56 46"),"OE: Sustainable Energy":r("17 25 8 52 30"),
"OE: Java":r("6"),"OE: Waste Management":r("51"),"OE: Maths for ML":r("32 21"),
"OE: Entrepreneurship":r("23 19"),"OE: English":r("10")}
F={}
for n,f in [("06","Q"),("08","Q"),("10","P Q"),("17","S"),("18","P D Q O"),("19","Q"),("21","Q"),("23","Q S"),("25","S"),("30","Q"),("32","P S"),("46","P Q S"),("50","P D W Q A O"),("51","Q"),("52","Q S"),("56","S")]:
    F["24001A02"+n]=f.split()
F[L]=["O"]
N=dict(Q="Quantum Technology",P="Power Electronics",S="Signals and Systems",O="OE-I Elective",D="Digital Circuits",W="Power Systems-II",A="Analog & Digital Circuits Lab")
rows=[(a,"PASS","") for a in passed_all]+[(a,"FAIL",";".join(N[c] for c in f)) for a,f in F.items()]+[(a,"UNKNOWN","") for a in ["24001A0213","24001A0245"]]
pd.DataFrame(rows,columns=["admission_no","status","failed_subjects"]).sort_values("admission_no").to_csv("data/students.csv",index=False)
pd.DataFrame([(s,a) for s,v in S.items() for a in v],columns=["subject","admission_no"]).to_csv("data/subject_passes.csv",index=False)
