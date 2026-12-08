# Final Thesis: AI-Powered Legal Document Analysis System

**Clause Detection, Category-Level Risk Prioritization and Plain-Language Explanation on CUAD**

Brac University, Department of Computer Science and Engineering
Group ID P25301051

Jerin Aktar, Afnan Mazumder, Shoyeb Hasan Sayem
Supervisor: Utsha Kumar Roy, Lecturer

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://clausify.streamlit.app)

**[Try the live app](https://clausify.streamlit.app)** , paste a contract and it returns a risk-prioritized report.

---

## What this is

A staged pipeline that reads a commercial contract, detects which of CUAD's 41 clause
categories it contains, extracts the clause text, attaches a High / Medium / Low risk level,
and presents the result as a risk-prioritized report a non-lawyer can act on.

## Repository layout

| Path | Contents |
|---|---|
| `app/` | **Clausify**, the Streamlit demonstration application |
| `research/` | Thesis code, experiments, results, report and IEEE paper |

## Live demo

The application is deployed on Streamlit Community Cloud:

**https://clausify.streamlit.app**

It runs on CPU and loads its weights from Hugging Face on first boot, so a cold start can
take a few minutes. Open it once before relying on it.

## Running the app locally

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

Model weights are not stored in this repository. They are published at
[`af123Af/clausify-models`](https://huggingface.co/af123Af/clausify-models) and download
automatically on first run. To use local checkpoints instead, set `CUAD_MODELS_DIR`.

## Dataset

CUAD v1, The Atticus Project, 510 commercial contracts annotated across 41 clause
categories, obtained from the Hugging Face hub (`theatticusproject/cuad`). It is downloaded
on first run and is not committed here.

## Headline results

Measured on a contract-level 80/20 split, 102 unseen contracts, 4,182 held-out decisions.

| Task | Result |
|---|---|
| Clause presence (TF-IDF + DistilBERT ensemble) | micro-F1 0.809, accuracy 88.43% |
| High-risk clauses found (recall-first, the app's default) | 90.3% on whole contracts, 88.6% as the app reads them |
| Span extraction | token-F1 0.779 on a window that holds the clause |
| End to end (right window and a good quote) | 59.6% of real clauses (first span model: 22.1%) |

In the first setup the windowed DistilBERT lost to a TF-IDF baseline (micro-F1 0.692 against
0.775). It turned out to read only about half of each window. Reading the whole window, it ties
the tuned baseline (0.797 against 0.785), and an ensemble of the two beats it (0.809). The setting
with the best micro-F1 finds only 54.0% of High-risk clauses, so the app uses the recall-first
setting instead. The summarizer still outputs one of 41 fixed category sentences rather than
summarizing each clause.

Full write-up in `research/project_report/`.
