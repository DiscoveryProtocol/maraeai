# 🏛️ Marae Knowledge Engine

A lightweight, deterministic knowledge retrieval system for Māori cultural data (Marae, Iwi, Hapū, Waka). Built without vector databases or black-box ML — just clean SQLite, weighted keyword matching, and human-in-the-loop learning.

## ✨ What Makes This Different

- **No vector bloat**: All knowledge stored as structured rows in SQLite
- **Transparent scoring**: Every answer comes from visible weights you can inspect and tune
- **Under 1ms response**: Runs on any device, no GPU needed
- **Learns from you**: Human feedback directly adjusts weights in the database

## 🏗️ Architecture (5 Layers)

| Layer | Component | Purpose |
|-------|-----------|---------|
| 1 | Data & Schema (SQLite) | Single source of truth for entities, taxonomies, keywords |
| 2 | Input Cleaner & Tokenizer | Strips stop words, extracts core terms + bigrams |
| 3 | Weight Accumulator Engine | Looks up keywords, sums weights, returns ranked results |
| 4 | Confidence Gates & Formatter | Prevents guessing, detects ties, structures output |
| 5 | Human Feedback Loop | Adjusts weights based on corrections (no retraining) |

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- No external dependencies (uses only `sqlite3`, `re`, `json` from stdlib)

### Run Locally
```bash
python marae_engine.py