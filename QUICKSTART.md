# Quick Start Guide

## Setup (5 minutes)

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set up API key

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-...
```

**Don't have an API key?** Get one at https://platform.openai.com/api-keys

**Cost estimate:** ~$0.50 for 1000 queries using `gpt-4o-mini`

---

## Run the Experiment (30 minutes)

### Option 1: Run all steps at once

```bash
chmod +x run_all.sh
./run_all.sh
```

### Option 2: Run steps individually

```bash
# Step 1: Load CodeSearchNet data
python 1_load_codesearchnet.py

# Step 2: Extract metadata
python 2_extract_metadata.py

# Step 3: Generate synthetic queries
python 3_generate_synthetic.py

# Step 4: Evaluate results
python 4_evaluate.py
```

---

## What You'll See

### After Step 1:
```
✓ Loaded 1000 query-code pairs
✓ Saved to data/codesearchnet_python.json
```

### After Step 2:
```
✓ Extracted metadata from 1000 queries
✓ Saved to data/metadata.json

=== METADATA STATISTICS ===
Query types: {'how_to', 'what_is', 'describe', 'implement'}
Complexities: {'simple', 'medium', 'complex'}
```

### After Step 3:
```
✓ Generated 1000 synthetic queries
✓ Saved to data/synthetic_queries.json

=== EXAMPLES ===
Example 1:
  Metadata: {'language': 'python', 'query_type': 'how_to', ...}
  Synthetic: "Calculate the factorial of a given number recursively."
```

### After Step 4:
```
=== EVALUATION RESULTS ===

1. Length Distribution:
   KS-test p-value: 0.4234 ✓ (distributions match)
   Real mean: 87.3 chars
   Synthetic mean: 89.1 chars

2. Vocabulary Overlap:
   Jaccard similarity: 0.731 ✓ (high overlap)

3. Diversity (distinct-2):
   Real: 0.847
   Synthetic: 0.823 ✓ (similar diversity)

✓ Saved plot to results/length_distribution.png

CONCLUSION:
✓ Synthetic queries are distributionally similar to real queries!
✓ Metadata-conditioned generation WORKS.
```

---

## Troubleshooting

### "OPENAI_API_KEY not found"
- Make sure you created `.env` file (not `.env.example`)
- Make sure the API key is valid and has credits

### "Package not installed"
- Run `pip install -r requirements.txt` again
- Make sure you're using Python 3.8+

### "Rate limit exceeded"
- The script will automatically retry
- Or reduce sample size in `1_load_codesearchnet.py` (change `max_samples=1000` to `max_samples=100`)

### "KS-test p-value < 0.05"
- This might happen with small sample sizes
- Try increasing `max_samples` to 5000 or 10000
- Or adjust the generation prompt in `3_generate_synthetic.py`

---

## Next Steps

Once you've validated the core idea:

1. **Scale up**: Increase `max_samples` to 10,000+
2. **Add more metrics**: Implement MMD, Wasserstein distance
3. **Try different metadata**: Add more features to the metadata schema
4. **Test other languages**: Change `language='python'` to `'java'`, `'javascript'`, etc.
5. **Behavioral evaluation**: Run queries through a coding agent and measure outcomes

---

## Files Generated

```
data/
├── codesearchnet_python.json      # Real queries
├── metadata.json                  # Extracted metadata
├── synthetic_queries.json         # Generated queries
└── evaluation_results.json        # Metrics

results/
└── length_distribution.png        # Visualization
```

---

## Questions?

Check the main README.md for more details.

