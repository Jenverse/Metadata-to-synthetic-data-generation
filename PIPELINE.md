# Pipeline Overview

## The Core Validation Experiment

```
┌─────────────────────────────────────────────────────────────────┐
│                    REAL WORLD (Enterprise)                      │
│                                                                 │
│  User Query → Coding Agent → Response                          │
│       ↓                                                         │
│  ❌ Query NOT stored (privacy)                                 │
│  ✓ Metadata stored (non-invertible)                           │
└─────────────────────────────────────────────────────────────────┘

                              ↓

┌─────────────────────────────────────────────────────────────────┐
│                    OUR EXPERIMENT (Proof)                       │
└─────────────────────────────────────────────────────────────────┘

STEP 1: Load Real Queries (CodeSearchNet)
┌──────────────────────────────────────────┐
│ Real Query: "Calculate factorial of n"  │
│ Code: def factorial(n): ...             │
└──────────────────────────────────────────┘
                ↓
         1_load_codesearchnet.py
                ↓
         data/codesearchnet_python.json


STEP 2: Extract Metadata (Simulate Privacy)
┌──────────────────────────────────────────┐
│ ❌ Original query: DELETED               │
│ ✓ Metadata: {                           │
│     language: "python",                  │
│     query_type: "how_to",                │
│     complexity: "simple",                │
│     has_parameters: true,                │
│     has_return: true                     │
│   }                                      │
└──────────────────────────────────────────┘
                ↓
         2_extract_metadata.py
                ↓
         data/metadata.json


STEP 3: Generate Synthetic Queries (From Metadata Only)
┌──────────────────────────────────────────┐
│ Input: metadata only                     │
│ LLM: "Generate query with these props"  │
│ Output: "Compute the factorial of a     │
│          given integer recursively."     │
└──────────────────────────────────────────┘
                ↓
         3_generate_synthetic.py
                ↓
         data/synthetic_queries.json


STEP 4: Evaluate Distributional Similarity
┌──────────────────────────────────────────┐
│ Real Queries    vs    Synthetic Queries  │
│                                          │
│ Length dist:    ✓ Match (p=0.42)        │
│ Vocabulary:     ✓ 73% overlap           │
│ Diversity:      ✓ Similar (0.85 vs 0.82)│
└──────────────────────────────────────────┘
                ↓
         4_evaluate.py
                ↓
         results/evaluation_results.json
         results/length_distribution.png
```

## Key Insight

**We never reconstruct the original query.**

Instead, we show that:
1. Metadata captures enough information about intent
2. Synthetic queries from metadata are distributionally similar to real queries
3. This enables learning without storing prompts

## Privacy Guarantee

```
Original Query → Metadata → Synthetic Query
     (lost)      (stored)      (generated)

Metadata is:
✓ Non-invertible (can't reconstruct original)
✓ Many-to-one (many queries → same metadata)
✓ Aggregated (k-anonymity)
```

## What This Proves for the Paper

1. ✅ **Feasibility**: Metadata-conditioned generation works
2. ✅ **Fidelity**: Synthetic queries match real distributions
3. ✅ **Privacy**: No original prompts stored or reconstructed
4. ✅ **Utility**: Can use synthetic data for evaluation/training

This is the **core validation** needed for the ICLR paper.

