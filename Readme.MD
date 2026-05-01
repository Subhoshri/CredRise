# CredRise: AI-Driven Alternative Credit Scoring
**UCO Bank Hackathon 2026: Team DedSec**

---

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

App opens at http://localhost:8501

---

1. Push this folder to a GitHub repo
2. Go to https://share.streamlit.io
3. Connect your GitHub repo
4. Set main file as `app.py`
5. Click Deploy, get a live URL in ~2 minutes

---

## File structure

```
credrise/
├── app.py          ← Main app + UI (all 3 pages)
├── scoring.py      ← Trust Engine + Credit Engine logic
├── insights.py     ← Insight Engine (reasons + suggestions)
├── comparison.py   ← Side-by-side comparison page
├── requirements.txt
└── README.md
```

---

## Pages

| Page | What it shows |
|------|---------------|
| My Credit Profile | Input form → score, loan range, reasons, suggestions |
| Compare Two Users | Same income, different behaviour → different score |
| About CredRise | System overview, 3 engines, key innovations |

---

## Demo script (for presentation)

1. Open **My Credit Profile**
2. Enter: Income ₹25,000, Expenses ₹23,500, Daily wage, Spend immediately, Misses bills frequently
3. Show score, loan range ₹52,000–₹78,000
4. Switch to **Compare Two Users**: Rahul vs Priya
5. Say: *"Same salary. Rahul gets ₹52K max. Priya gets ₹1.05 lakh. The system rewards behaviour, not income."*
6. Switch back to Profile, change answers to better habits, show score jump live

---

*Prototype uses synthetic data only. Not financial advice.*