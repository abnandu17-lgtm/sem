
import os
import re
import random
import html
import textwrap
from pathlib import Path

import pandas as pd
import streamlit as st

BASE = Path(__file__).parent
CSV = BASE / "data" / "students.csv"

COLS = ["admission_no", "status", "failed_subjects"]

PASS_DIALOGUES = [
    ("ACADEMIC WEAPON 🔥", "Bro came, wrote, conquered!"),
    ("MAIN CHARACTER ENERGY 🗿", "The semester tried to defeat you. It failed."),
    ("LEGENDARY PERFORMANCE 👑", "Your parents can finally sleep peacefully."),
    ("THALA FOR A REASON 😎", "No backlogs. Just pure dominance."),
    ("MISSION PASSED 🚀", "Respect +1000. Tension -100."),
    ("GOAT STATUS 🐐", "Even supplementary exams don't know you."),
    ("VIRAT KOHLI MODE 🏏", "What a chase! Match finished successfully!")
]

FAIL_DIALOGUES = [
    ("BRO GOT COOKED 💀", "The question paper won this round."),
    ("BACKLOG DLC UNLOCKED 🎮", "New missions have entered your semester."),
    ("INTERVAL BLOCK 🍿", "Picture abhi baaki hai mere dost!"),
    ("VILLAIN ORIGIN STORY 😭", "This is character development."),
    ("COMEBACK LOADING 🔥", "Legends are not made in easy situations."),
    ("MISSION FAILED 💀", "Don't worry bro. Rematch is coming."),
    ("QUANTUM CONFUSION 🧠", "Even quantum physics couldn't predict this.")
]

st.set_page_config(
    page_title="EEE 3-1 Results 2026",
    page_icon="🎓",
    layout="centered"
)


# CSS DESIGN AND EFFECTS

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=Bungee&display=swap');

.stApp {
    background: #100d19;
    color: white;
}

.block-container {
    max-width: 750px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* HEADER */

.hero {
    text-align: center;
    padding: 25px 12px;
    border-radius: 15px;
    background: #1c1728;
    margin-bottom: 30px;
    border: 1px solid #393047;
}

.hero h1 {
    font-family: 'Bungee', sans-serif;
    font-size: clamp(25px, 6vw, 40px);
    color: white;
}

.hero p {
    color: #cccccc;
    font-size: 14px;
}

/* RESULT CARD */

.result-card {
    position: relative;
    overflow: hidden;
    padding: 30px 18px;
    border-radius: 20px;
    margin-top: 25px;
    text-align: center;
}

.pass-card {
    background: linear-gradient(
        135deg,
        #064e3b,
        #059669,
        #34d399
    );
    border: 2px solid #a7f3d0;
    animation: reveal 0.8s ease-out,
               passGlow 2s infinite alternate;
}

.fail-card {
    background: linear-gradient(
        135deg,
        #881337,
        #e11d48,
        #fb7185
    );
    border: 2px solid #fecdd3;
    animation: reveal 0.8s ease-out,
               failGlow 1.5s infinite alternate;
}

.result-status {
    font-family: 'Bungee', sans-serif;
    font-size: clamp(42px, 10vw, 65px);
    color: white;
    animation: textPop 0.8s ease-out;
}

.result-adm {
    font-size: 18px;
    font-weight: 700;
}

.result-message {
    font-size: 17px;
    font-weight: 600;
}

/* DIALOGUE */

.dialogue-card {
    background: linear-gradient(
        135deg,
        #29213a,
        #42315e
    );
    border: 1px solid #8065a5;
    border-radius: 15px;
    padding: 20px;
    margin-top: 18px;
    text-align: center;
    animation: reveal 1s ease-out;
}

.dialogue-card h3 {
    color: #ffd43b;
    font-size: 22px;
}

.dialogue-card p {
    color: white;
    font-size: 16px;
}

/* FAILED SUBJECTS */

.subject {
    background: #30243b;
    border: 1px solid #77617e;
    padding: 12px;
    border-radius: 9px;
    margin: 8px 0;
    animation: reveal 0.5s ease-out;
    transition: transform 0.2s ease;
}

.subject:hover {
    transform: translateX(8px);
}

/* FAIL CELEBRATION */

.fail-celebration {
    text-align: center;
    font-size: clamp(25px, 7vw, 40px);
    padding: 15px;
    animation: failShake 0.5s infinite;
}

.skull-rain {
    text-align: center;
    font-size: 30px;
    letter-spacing: 8px;
    padding: 12px;
    animation: skullFall 1s ease-in-out infinite alternate;
}

.fail-alert {
    text-align: center;
    padding: 18px;
    margin-top: 15px;
    border-radius: 15px;
    background: linear-gradient(
        135deg,
        #4c0519,
        #be123c,
        #881337
    );
    border: 2px solid #fb7185;
    animation: alertGlow 1s infinite alternate;
}

/* BUTTON */

.stButton button {
    width: 100%;
    border-radius: 10px;
    background: #ffd43b;
    color: #17111f;
    font-weight: 800;
    border: none;
    min-height: 48px;
    transition: all 0.2s ease;
}

.stButton button:hover {
    background: #ffe477;
    color: #17111f;
    transform: scale(1.02);
}

/* ANIMATIONS */

@keyframes reveal {
    0% {
        opacity: 0;
        transform: scale(0.5) rotate(-3deg);
    }

    70% {
        transform: scale(1.05);
    }

    100% {
        opacity: 1;
        transform: scale(1) rotate(0);
    }
}

@keyframes passGlow {
    from {
        box-shadow: 0 0 10px #10b981;
    }

    to {
        box-shadow:
            0 0 35px #34d399,
            0 0 60px #facc15;
    }
}

@keyframes failGlow {
    from {
        box-shadow: 0 0 10px #e11d48;
    }

    to {
        box-shadow: 0 0 35px #fb7185;
    }
}

@keyframes textPop {
    from {
        transform: scale(0.2);
        opacity: 0;
    }

    to {
        transform: scale(1);
        opacity: 1;
    }
}

@keyframes failShake {
    0%, 100% {
        transform: rotate(0deg);
    }

    25% {
        transform: rotate(-5deg);
    }

    75% {
        transform: rotate(5deg);
    }
}

@keyframes skullFall {
    from {
        transform: translateY(-10px);
    }

    to {
        transform: translateY(15px);
    }
}

@keyframes alertGlow {
    from {
        box-shadow: 0 0 10px #e11d48;
    }

    to {
        box-shadow: 0 0 35px #fb7185;
    }
}

footer {
    visibility: hidden;
}

@media (prefers-reduced-motion: reduce) {
    .result-card,
    .result-status,
    .dialogue-card,
    .subject,
    .fail-celebration,
    .skull-rain,
    .fail-alert {
        animation: none !important;
    }
}

</style>
""", unsafe_allow_html=True)


# VALIDATION

def validate(df):

    if list(df.columns) != COLS:
        return "Invalid CSV columns."

    if df.admission_no.duplicated().any():
        return "Duplicate admission numbers found."

    if not df.admission_no.str.fullmatch(
        r"\d{5}A\d{4}"
    ).all():
        return "Invalid admission number found."

    if not df.status.isin(
        ["PASS", "FAIL", "UNKNOWN"]
    ).all():
        return "Invalid result status."

    if (
        (df.status == "FAIL")
        != (df.failed_subjects.str.strip() != "")
    ).any():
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


# LOAD CSV

try:
    df = pd.read_csv(CSV, dtype=str).fillna("")
    problem = validate(df)

except Exception as e:
    problem = str(e)

if problem:
    st.error(f"Result data could not be loaded. {problem}")
    st.stop()


# SEARCH FORM

st.markdown("## 🔍 Find Your Result")

with st.form("result_form"):

    query = st.text_input(
        "Enter your admission number",
        placeholder="e.g. 24001A0233",
        max_chars=20
    )

    submitted = st.form_submit_button(
        "🚀 VIEW RESULT"
    )


# DISPLAY RESULT

if submitted:

    adm = re.sub(r"\s", "", query).upper()

    if not adm:

        st.warning("Please enter your admission number.")

    elif not re.fullmatch(r"\d{5}A\d{4}", adm):

        st.warning("Enter a valid admission number.")

    else:

        hit = df[df.admission_no == adm]

        if hit.empty:

            st.error("🚫 Admission number not found.")
            st.info("Check your admission number and try again.")

        else:

            row = hit.iloc[0]

            if row.status == "UNKNOWN":

                st.info(
                    f"{adm}: Result not available in the provided result sheets."
                )

                st.write(
                    "Please confirm with the department."
                )

            else:

                passed = row.status == "PASS"

                fails = [
                    s.strip()
                    for s in row.failed_subjects.split(";")
                    if s.strip()
                ]

                if passed:

                    dialogue = random.Random(adm).choice(
                        PASS_DIALOGUES
                    )

                    card_class = "pass-card"
                    emoji = "🏆"

                else:

                    dialogue = random.Random(adm).choice(
                        FAIL_DIALOGUES
                    )

                    card_class = "fail-card"
                    emoji = "💀"

                # RESULT CARD

                result_html = textwrap.dedent(f"""
                <div class="result-card {card_class}">
                    <div style="font-size:60px">{emoji}</div>
                    <div class="result-adm">{html.escape(adm)}</div>
                    <div class="result-status">{row.status}</div>
                    <div class="result-message">
                        Failed Subjects: {len(fails)}
                    </div>
                </div>
                """)

                st.markdown(
                    result_html,
                    unsafe_allow_html=True
                )

                # FUNNY DIALOGUE

                dialogue_html = textwrap.dedent(f"""
                <div class="dialogue-card">
                    <h3>{html.escape(dialogue[0])}</h3>
                    <p>{html.escape(dialogue[1])}</p>
                </div>
                """)

                st.markdown(
                    dialogue_html,
                    unsafe_allow_html=True
                )

                # PASS CELEBRATION

                if passed:

                    st.balloons()

                    st.success(
                        "🏆 CONGRATULATIONS! SEMESTER CLEARED!"
                    )

                    st.markdown("""
                    <div class="dialogue-card">
                        <h3>🎉 LEGENDARY PERFORMANCE 🎉</h3>
                        <p>Mission accomplished. No backlogs!</p>
                        <p>Parents: Proud. Friends: Jealous. 😎</p>
                    </div>
                    """, unsafe_allow_html=True)

                # FAIL CELEBRATION

                else:

                    st.markdown("""
                    <div class="fail-alert">
                        <h2>🚨 BACKLOG ALERT 🚨</h2>
                        <p style="font-size:25px">
                            💀 😭 💔 🥀 💀
                        </p>
                        <h3>THE QUESTION PAPER WON!</h3>
                        <p>But the comeback is loading...</p>
                    </div>

                    <div class="fail-celebration">
                        💀 😭 💔 🥀 💀
                    </div>

                    <div class="skull-rain">
                        💀 💀 💀 💀 💀
                    </div>
                    """, unsafe_allow_html=True)

                    st.error(
                        "💀 SEMESTER BOSS DEFEATED YOU THIS TIME!"
                    )

                    st.warning(
                        "🔥 YOUR COMEBACK STORY STARTS NOW!"
                    )

                    st.markdown("### 📚 Failed Subjects")

                    for subject in fails:

                        subject_html = textwrap.dedent(f"""
                        <div class="subject">
                            💀 {html.escape(subject)}
                        </div>
                        """)

                        st.markdown(
                            subject_html,
                            unsafe_allow_html=True
                        )

                    st.info(
                        "One semester cannot decide your future. Keep going! 💪"
                    )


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

                    st.success(
                        "Results saved successfully!"
                    )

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
