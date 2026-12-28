
import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st

BASE = Path(__file__).parent
CSV = BASE / "data" / "students.csv"

COLS = ["admission_no", "status", "failed_subjects"]

st.set_page_config(
    page_title="EEE 3-1 Results 2026",
    page_icon="🎓",
    layout="centered"
)

# SIMPLE UI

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

.hero {
    text-align: center;
    padding: 25px 12px;
    border-radius: 15px;
    background: #1c1728;
    margin-bottom: 30px;
}

.hero h1 {
    font-family: 'Bungee', sans-serif;
    font-size: clamp(25px, 6vw, 40px);
    color: #ffffff;
}

.hero p {
    font-family: 'Space Grotesk', sans-serif;
    color: #cccccc;
    font-size: 14px;
}

.result-box {
    background: transparent;
    border: 1px solid #777777;
    border-radius: 10px;
    padding: 20px;
    margin-top: 20px;
}

.result-status {
    font-size: 35px;
    font-weight: 700;
    margin: 10px 0;
}

.subject {
    padding: 10px;
    margin: 7px 0;
    border: 1px solid #555555;
    border-radius: 7px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# VALIDATE DATA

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
    st.error(f"Result data could not be loaded. {problem}")
    st.stop()


# RESULT SEARCH

st.markdown("## 🔍 Find Your Result")

query = st.text_input(
    "Enter your admission number",
    placeholder="for ex:24001A0233",
    max_chars=20
)

adm = re.sub(r"\s", "", query).upper()


if adm:

    hit = df[df.admission_no == adm]

    if hit.empty:

        st.warning("Admission number not found. Please check and try again.")

    else:

        row = hit.iloc[0]

        if row.status == "UNKNOWN":

            st.info(
                f"{adm}: Result not available in the provided result sheets."
            )

            st.write("Please confirm with the department.")

        else:

            fails = [
                subject.strip()
                for subject in row.failed_subjects.split(";")
                if subject.strip()
            ]

            st.markdown("---")

            st.markdown(f"### Admission Number: {adm}")

            st.markdown(
                f'<div class="result-box">'
                f'<div class="result-status">{row.status}</div>'
                f'<p>Failed Subjects: {len(fails)}</p>'
                f'</div>',
                unsafe_allow_html=True
            )

            if row.status == "PASS":

                st.success("Congratulations! You have passed the semester.")

                st.write("You survived the semester. Well done! 👏")

                st.balloons()

            else:

                st.write("### Failed Subjects")

                for subject in fails:

                    st.markdown(
                        f'<div class="subject">{subject}</div>',
                        unsafe_allow_html=True
                    )

                st.write("Don't give up. Comeback season starts now! 💪")


# ADMIN PANEL

with st.expander("Admin Panel"):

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


# FOOTER - UNCHANGED

st.markdown("""
<div style="text-align:center;color:#80758f;padding:20px">
    Made for EEE students ❤️<br>
    Unofficial result viewer. Confirm results with JNTUA.<br>
    All the best, legends! 🗿
</div>
""", unsafe_allow_html=True)
