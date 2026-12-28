
import os
import random
import re
from pathlib import Path

import pandas as pd
import streamlit as st

BASE = Path(__file__).parent
CSV = BASE / "data" / "students.csv"

COLS = ["admission_no", "status", "failed_subjects"]

PASS_DIALOGUES = [
    ("ACADEMIC WEAPON 🔥", "Bro didn't come to play. He came to destroy the question paper."),
    ("MAIN CHARACTER 🗿", "The semester tried. The semester failed."),
    ("LEGENDARY PERFORMANCE 👑", "Parents can sleep peacefully tonight."),
    ("THALA FOR A REASON 😎", "No backlogs. Just pure dominance."),
    ("MISSION PASSED ✅", "Respect +1000. Tension -100."),
    ("VIRAT KOHLI MODE 🏏", "Chase completed successfully. What a knock!"),
    ("GOAT STATUS 🐐", "Even the supplementary exams are unemployed."),
]

FAIL_DIALOGUES = [
    ("BRO GOT COOKED 💀", "The question paper won this round. Rematch loading..."),
    ("BACKLOG DLC UNLOCKED 🎮", "New missions have been added to your semester."),
    ("INTERVAL BLOCK 🍿", "Picture abhi baaki hai mere dost!"),
    ("VILLAIN ORIGIN STORY 😭", "They laughed at me. Now I have supplementary exams."),
    ("SIT DOWN BRO 💀", "Even Google doesn't have answers for this situation."),
    ("COMEBACK LOADING 🔥", "Failure is temporary. Backlog memories are permanent."),
    ("MISSION FAILED ❌", "Don't worry bro. Even legends have bad days."),
]

UNKNOWN_DIALOGUES = [
    "Your result is playing hide and seek 👀",
    "Not found in the available result sheets.",
    "Bro is currently classified information 🕵️",
]

st.set_page_config(
    page_title="EEE 3-1 Results",
    page_icon="🎓",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=Bungee&display=swap');

.stApp {
    background: #100d19;
    color: #ffffff;
}
.block-container {
    max-width: 750px;
    padding-top: 2rem;
}
h1, h2, h3, p, label {
    font-family: 'Space Grotesk', sans-serif;
}
.hero {
    text-align: center;
    padding: 25px 12px;
    border: 1px solid #393047;
    border-radius: 18px;
    background: #1c1728;
    margin-bottom: 20px;
}
.hero h1 {
    font-family: 'Bungee', sans-serif;
    color: #ffd43b;
    font-size: clamp(25px, 6vw, 40px);
    margin-bottom: 5px;
}
.hero p {
    color: #b9aecb;
    font-size: 14px;
}
.result {
    background: #1c1728;
    padding: 25px;
    border-radius: 18px;
    border: 2px solid var(--accent);
    margin-top: 20px;
    text-align: center;
}
.result-status {
    font-family: 'Bungee', sans-serif;
    font-size: clamp(40px, 10vw, 65px);
    color: var(--accent);
}
.dialogue {
    background: #29213a;
    padding: 17px;
    border-radius: 12px;
    margin-top: 15px;
    text-align: center;
}
.dialogue h3 {
    color: #ffd43b;
    font-size: 21px;
}
.subject {
    background: #30243b;
    padding: 10px 14px;
    border-radius: 9px;
    margin: 7px 0;
    text-align: left;
}
.stButton button {
    border-radius: 10px;
    background: #ffd43b;
    color: #17111f;
    border: none;
    font-weight: 700;
    width: 100%;
}
[data-testid="stMetric"] {
    background: #1c1728;
    padding: 12px;
    border-radius: 12px;
    border: 1px solid #393047;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


def validate(df):

    if list(df.columns) != COLS:
        return "Invalid CSV columns."

    if df.admission_no.duplicated().any():
        return "Duplicate admission numbers found."

    if not df.admission_no.str.fullmatch(r"\d{5}A\d{4}").all():
        return "Invalid admission number found."

    if not df.status.isin(["PASS", "FAIL", "UNKNOWN"]).all():
        return "Invalid result status."

    if ((df.status == "FAIL") !=
            (df.failed_subjects.str.strip() != "")).any():
        return "Failed subjects must be provided only for FAIL students."

    return None


# HEADER

st.markdown("""
<div class="hero">
    <h1>EEE 3-1 RESULTS</h1>
    <p>JNTUA | 2026 | THE SEMESTER SURVIVAL ARENA</p>
    <p>One roll number. One result. Unlimited emotions. 💀</p>
</div>
""", unsafe_allow_html=True)


# LOAD DATA

try:
    df = pd.read_csv(CSV, dtype=str).fillna("")
    problem = validate(df)

except Exception as e:
    problem = str(e)

if problem:
    st.error(f"Result data error: {problem}")
    st.stop()


# STATISTICS

st.subheader("📊 Semester Statistics")

a, b, c = st.columns(3)

a.metric("Students", int((df.status != "UNKNOWN").sum()))
b.metric("Passed", int((df.status == "PASS").sum()))
c.metric("Failed", int((df.status == "FAIL").sum()))

st.divider()


# SEARCH

st.markdown("### 🔍 Find Your Fate")

query = st.text_input(
    "Enter your admission number",
    placeholder="24001A0233",
    max_chars=20
)

adm = re.sub(r"\s", "", query).upper()

if adm:

    hit = df[df.admission_no == adm]

    if hit.empty:

        st.error("🚫 Admission number not found.")
        st.info("Check your admission number. Even Google can't help with a typo.")

    else:

        row = hit.iloc[0]

        if row.status == "UNKNOWN":

            st.warning(random.choice(UNKNOWN_DIALOGUES))
            st.info("Please confirm with the college.")

        else:

            passed = row.status == "PASS"

            if passed:
                accent = "#39e99a"
                dialogue = random.Random(adm).choice(PASS_DIALOGUES)
                emoji = "🏆"

            else:
                accent = "#ff5577"
                dialogue = random.Random(adm).choice(FAIL_DIALOGUES)
                emoji = "💀"

            fails = [
                s.strip()
                for s in row.failed_subjects.split(";")
                if s.strip()
            ]

            st.markdown(f"""
            <div class="result" style="--accent:{accent}">
                <div style="font-size:45px">{emoji}</div>
                <div style="font-size:17px">{adm}</div>
                <div class="result-status">{row.status}</div>
                <div style="font-size:17px">
                    Failed Subjects: <b>{len(fails)}</b>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="dialogue">
                <h3>{dialogue[0]}</h3>
                <p>{dialogue[1]}</p>
            </div>
            """, unsafe_allow_html=True)

            if passed:

                st.balloons()
                st.success("Congratulations! Semester cleared.")

            else:

                st.markdown("### 📚 Backlog List")

                for subject in fails:
                    st.markdown(
                        f'<div class="subject">💀 {subject}</div>',
                        unsafe_allow_html=True
                    )

                st.warning("Comeback season starts now. Don't give up!")


# MEME ZONE

st.divider()

st.markdown("### 😂 EEE Students Meme Zone")

memes = [
    ("Before results", "😎 Bro, I wrote everything in the exam."),
    ("During results", "🙏 God, just this once."),
    ("After PASS", "🗿 I was never worried."),
    ("After FAIL", "💀 The paper was out of syllabus."),
    ("When friends ask your result", "📵 This subscriber is currently unavailable."),
    ("When parents ask", "😭 Network issue, call you later."),
    ("After seeing Quantum Technology", "🧠 Even quantum physics couldn't predict this."),
    ("When all subjects are cleared", "👑 History will remember this day."),
]

for title, message in memes:

    with st.expander(title):
        st.markdown(f"### {message}")


# ADMIN PANEL

with st.expander("🔐 Admin Panel"):

    secret = os.environ.get("ADMIN_PASSWORD", "")

    if not secret:

        st.caption(
            "Admin editing disabled. "
            "Set ADMIN_PASSWORD in Streamlit Secrets to enable it."
        )

    else:

        password = st.text_input(
            "Admin Password",
            type="password"
        )

        if password and password == secret:

            new = st.data_editor(
                df,
                num_rows="dynamic",
                hide_index=True
            )

            if st.button("Save Results"):

                new = new.fillna("")
                err = validate(new)

                if err:
                    st.error(err)

                else:
                    new.to_csv(CSV, index=False)
                    st.success("Results saved successfully!")

        elif password:

            st.error("Incorrect password.")


# FOOTER

st.markdown("""
<div style="text-align:center;color:#80758f;padding:20px">
    Made for EEE students ❤️<br>
    Unofficial result viewer. Confirm results with JNTUA.<br>
    All the best, legends! 🗿
</div>
""", unsafe_allow_html=True)
