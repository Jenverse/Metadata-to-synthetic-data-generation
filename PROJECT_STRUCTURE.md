# Project Structure

## Complete File Tree

```
ICLR Research/
│
├── 📄 Core Pipeline Scripts (Run these in order)
│   ├── 1_load_codesearchnet.py      # Load real queries from CodeSearchNet
│   ├── 2_extract_metadata.py        # Extract non-invertible metadata
│   ├── 3_generate_synthetic.py      # Generate synthetic queries from metadata
│   └── 4_evaluate.py                # Compare real vs synthetic distributions
│
├── 📚 Documentation
│   ├── README.md                    # Project overview
│   ├── QUICKSTART.md                # Step-by-step setup guide
│   ├── SUMMARY.md                   # Executive summary
│   ├── PIPELINE.md                  # Visual pipeline diagram
│   ├── PAPER_CLAIMS.md              # What this proves for the paper
│   └── PROJECT_STRUCTURE.md         # This file
│
├── ⚙️ Configuration
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # API key template
│   ├── .gitignore                   # Git ignore rules
│   └── run_all.sh                   # One-command execution script
│
└── 📁 Data & Results (generated when you run the scripts)
    ├── data/
    │   ├── codesearchnet_python.json    # Real queries
    │   ├── metadata.json                # Extracted metadata
    │   ├── synthetic_queries.json       # Generated queries
    │   └── evaluation_results.json      # Metrics
    │
    └── results/
        └── length_distribution.png      # Visualization
```

---

## What Each File Does

### Pipeline Scripts

| File | Purpose | Input | Output |
|------|---------|-------|--------|
| `1_load_codesearchnet.py` | Download real code queries | HuggingFace API | `data/codesearchnet_python.json` |
| `2_extract_metadata.py` | Extract metadata | Real queries | `data/metadata.json` |
| `3_generate_synthetic.py` | Generate synthetic queries | Metadata | `data/synthetic_queries.json` |
| `4_evaluate.py` | Statistical evaluation | Real + Synthetic | `data/evaluation_results.json` + plots |

### Documentation Files

| File | Purpose | Audience |
|------|---------|----------|
| `README.md` | High-level overview | Everyone |
| `QUICKSTART.md` | Setup instructions | First-time users |
| `SUMMARY.md` | Executive summary | Decision makers |
| `PIPELINE.md` | Technical details | Researchers |
| `PAPER_CLAIMS.md` | Paper validation | Paper authors |
| `PROJECT_STRUCTURE.md` | File organization | Developers |

---

## Quick Start

### Option 1: Run Everything at Once
```bash
chmod +x run_all.sh
./run_all.sh
```

### Option 2: Run Step by Step
```bash
python 1_load_codesearchnet.py
python 2_extract_metadata.py
python 3_generate_synthetic.py
python 4_evaluate.py
```

---

## Data Flow

```
CodeSearchNet (HuggingFace)
        ↓
[1_load_codesearchnet.py]
        ↓
data/codesearchnet_python.json (1000 real queries)
        ↓
[2_extract_metadata.py]
        ↓
data/metadata.json (metadata only, no original text)
        ↓
[3_generate_synthetic.py] + OpenAI API
        ↓
data/synthetic_queries.json (1000 synthetic queries)
        ↓
[4_evaluate.py]
        ↓
data/evaluation_results.json + results/length_distribution.png
```

---

## File Sizes (Approximate)

| File | Size | Notes |
|------|------|-------|
| `data/codesearchnet_python.json` | ~2 MB | 1000 queries |
| `data/metadata.json` | ~200 KB | Metadata only |
| `data/synthetic_queries.json` | ~500 KB | Generated queries |
| `data/evaluation_results.json` | ~5 KB | Metrics |
| `results/length_distribution.png` | ~100 KB | Plot |

**Total:** ~3 MB for 1000 queries

---

## Dependencies

### Python Packages
- `datasets` - Load CodeSearchNet from HuggingFace
- `openai` - Generate synthetic queries
- `numpy`, `scipy` - Statistical tests
- `matplotlib`, `seaborn` - Visualizations
- `tqdm` - Progress bars

### External APIs
- OpenAI API (requires API key)
- HuggingFace Datasets (free, no key needed)

---

## Customization Points

### Change Dataset Size
In `1_load_codesearchnet.py`:
```python
max_samples=1000  # Change to 100, 5000, 10000, etc.
```

### Change Programming Language
In `1_load_codesearchnet.py`:
```python
language='python'  # Change to 'java', 'javascript', etc.
```

### Change LLM Model
In `3_generate_synthetic.py`:
```python
model='gpt-4o-mini'  # Change to 'gpt-4', 'gpt-3.5-turbo', etc.
```

### Add More Metadata Features
In `2_extract_metadata.py`, add to `extract_metadata()`:
```python
metadata = {
    # ... existing features ...
    'new_feature': self.extract_new_feature(code),
}
```

---

## Output Files Explained

### `data/codesearchnet_python.json`
```json
[
  {
    "query": "Calculate the factorial of a number",
    "code": "def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n-1)",
    "func_name": "factorial",
    "language": "python"
  },
  ...
]
```

### `data/metadata.json`
```json
[
  {
    "original_query": "Calculate the factorial of a number",
    "metadata": {
      "language": "python",
      "query_type": "how_to",
      "complexity": "simple",
      "query_length": "short",
      "has_parameters": true,
      "has_return": true
    }
  },
  ...
]
```

### `data/synthetic_queries.json`
```json
[
  {
    "synthetic_query": "Compute the factorial of a given integer recursively.",
    "metadata": {
      "language": "python",
      "query_type": "how_to",
      "complexity": "simple",
      "query_length": "short",
      "has_parameters": true,
      "has_return": true
    }
  },
  ...
]
```

### `data/evaluation_results.json`
```json
{
  "length_distribution": {
    "ks_statistic": 0.042,
    "p_value": 0.423,
    "real_mean": 87.3,
    "synthetic_mean": 89.1
  },
  "vocabulary": {
    "jaccard_similarity": 0.731,
    "real_vocab_size": 1247,
    "synthetic_vocab_size": 1189
  },
  "diversity": {
    "real_distinct_2": 0.847,
    "synthetic_distinct_2": 0.823
  }
}
```

---

## Next Steps

1. **Run the experiment** → See `QUICKSTART.md`
2. **Understand the results** → See `SUMMARY.md`
3. **Update your paper** → See `PAPER_CLAIMS.md`
4. **Scale up** → Increase `max_samples` to 10,000+
5. **Customize** → Add more metadata features or try different languages

---

## Support

- **Setup issues?** → Check `QUICKSTART.md` troubleshooting section
- **Understanding the pipeline?** → Read `PIPELINE.md`
- **Paper writing?** → See `PAPER_CLAIMS.md`
- **General questions?** → Start with `README.md`

