# Trie-Based Firewall Engine

A production-quality dashboard demonstrating a character-based Trie matching engine for simulating extremely fast firewall prefix rules.

## Features
- **Trie Engine Execution**: Extremely scalable prefix matching utilizing O(L) time complexity, where L is prefix length.
- **Rule Tracking**: Live rule adjustments with active metric aggregators. 
- **Graphing Subsystem**: Real-time hierarchical visual output of the Trie.
- **Micro-Simulation Environment**: Traffic IP generation testing the structural performance limits of Trie matching vs a Linear baseline.
- **Stunning UI**: Designed with `streamlit` featuring premium aesthetics, rich card layouts, custom CSS, data tables, and dynamic latency coloring.

## Architecture

```text
       ┌───────────────┐
       │     app.py    │ 
       │ (Streamlit UI)│
       └───────┬───────┘
               │ 
       ┌───────▼───────┐        ┌───────────────┐
       │   trie.py     │◄───────┤    utils.py   │
       │ (Rule Engine) │        │ (Data/Viz)    │
       └───────────────┘        └───────────────┘
               ▲
               │
       ┌───────┴───────┐
       │   linear.py   │
       │  (Baseline)   │
       └───────────────┘
```

## Running the Application

Ensure you are utilizing Python 3.10+.

1. Install requirements
```bash
pip install -r requirements.txt
```

2. Run the platform
```bash
streamlit run app.py
```
