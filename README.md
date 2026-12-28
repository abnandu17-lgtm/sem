# EEE 3-1 Results 2026

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Admin
Set ADMIN_PASSWORD before starting. On free cloud hosting, edits can be lost on restart, so also update the CSV in your repository.

## Test
    python test_app.py

## Data notes
- students.csv: results. subject_passes.csv: subject-wise passes transcribed from the photos.
- "Signals and Systems" failures follow the class list's PE-I assumption. The sheet also has Electrical Safety as a PE-I option, and these students appear in neither.
- 24001A0213 and 24001A0245 are UNKNOWN.
- Unofficial. Anyone with a number can see that result, so share it only with classmates who agree.
