# LLM Monitor

Which language model fits which job? This tool scores models for five business uses and explains the ranking. Built for the EPINEON AI Challenge 2026.

[![tests](https://github.com/AdamBentahar/llm-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/AdamBentahar/llm-monitor/actions/workflows/tests.yml)

## How it works

```mermaid
flowchart LR
    H[Hugging Face API<br/>popular open models] --> N[Normalise<br/>0 to 100]
    A[Benchmark snapshot<br/>15 models] --> N
    N --> D[(SQLite)]
    D --> S[Weighted score<br/>per use case]
    S --> API[REST API]
    S --> UI[Streamlit dashboard]
    S --> R[Daily digest]
```

| Profile | Intelligence | Speed | Price | Context |
|---|---:|---:|---:|---:|
| `coding` | 40% | 25% | 20% | 15% |
| `reasoning` | 50% | 15% | 15% | 20% |
| `rag` | 25% | 20% | 20% | 35% |
| `agents` | 35% | 30% | 20% | 15% |
| `minimum_cost` | 20% | 20% | 50% | 10% |

## Run it

```bash
pip install -r requirements.txt
python backend/collector/run.py                 # collect and score
uvicorn backend.api.main:app --reload           # API on :8000/docs
streamlit run frontend/dashboard.py             # dashboard
python scheduler.py                             # refresh every 24 hours
```

`GET /recommend?profile=coding&commercial=true` returns the top three models under a permissive licence.

## Good to know

- Speed, price and intelligence figures are a **snapshot copied by hand** from artificialanalysis.ai in March 2026. They are out of date for choosing a model today. The Hugging Face list is live.
- Hugging Face models come without benchmark figures, so they are listed but not ranked.
- Two scoring faults were fixed in December 2026: a model with no known price was scored as if it were free, and Llama and Gemma models were labelled MIT or Apache although they have their own licences.

---
Built by [Adam Bentahar](https://github.com/AdamBentahar), industrial engineering student at ESITH.
