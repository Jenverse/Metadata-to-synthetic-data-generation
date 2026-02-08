# Reconstructing User Intent Without Prompts: A Metadata-Conditioned Blueprint for Synthetic Data in Enterprise Coding Agents

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

**ICLR 2026 Submission**

## Abstract

Enterprise AI coding assistants face a fundamental challenge: privacy regulations (GDPR, HIPAA) prohibit storing user prompts and outputs, yet continual learning requires training data. We propose a privacy-preserving approach that generates synthetic queries from non-invertible metadata alone. Through a rigorous ablation study on 500 real coding queries from CodeSearchNet, we demonstrate that metadata-conditioned generation reduces distributional distance from real queries by **74%** compared to generic LLM generation, while preserving **92%** of vocabulary diversity.

## Key Findings

- 🎯 **74% reduction** in distributional distance from real queries
- 📊 **92% preservation** of vocabulary diversity
- 🔒 **Privacy-preserving**: No user prompts stored, only non-invertible metadata
- ✅ **GDPR/HIPAA compliant**: Enables continual learning in regulated environments

## Repository Structure

```
.
├── publication/                          # Publication-ready materials
│   ├── PAPER_ABLATION_STUDY.md          # Complete paper (301 lines)
│   ├── README.md                         # Publication materials guide
│   ├── SUBMISSION_CHECKLIST.md           # Pre-submission checklist
│   ├── figure1_distributional_comparison.pdf/.png
│   ├── figure2_distance_from_original.pdf/.png
│   ├── figure3_vocabulary_diversity.pdf/.png
│   └── table1_summary_statistics.csv/.tex
│
├── data/                                 # Data directory (excluded from git)
│   ├── codesearchnet_python.json        # Original dataset (500 queries)
│   ├── metadata_rich.json               # Extracted metadata (27 features)
│   ├── synthetic_queries_rich.json      # With-Metadata synthetic queries
│   ├── synthetic_queries_NO_METADATA.json  # No-Metadata baseline
│   └── synthetic_dataset_clean.json     # Clean synthetic dataset
│
├── results/                              # Results directory (excluded from git)
│   └── [Various analysis outputs]
│
├── 1_load_codesearchnet.py              # Step 1: Load dataset
├── 2_extract_metadata_RICH.py           # Step 2: Extract rich metadata
├── 3_generate_synthetic.py              # Step 3: Generate with metadata
├── 3_generate_synthetic_NO_METADATA.py  # Step 3b: Generate without metadata (baseline)
├── compare_THREE_WAY.py                 # Three-way ablation comparison
├── generate_publication_figures.py      # Generate publication-quality figures
├── generate_publication_results.py      # Generate initial results
│
├── .env.example                         # Example environment file
├── .gitignore                           # Git ignore rules
├── requirements.txt                     # Python dependencies
└── README.md                            # This file
```

## Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/Jenverse/iclr-metadata-synthesis.git
cd iclr-metadata-synthesis

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 2. Run the Pipeline

```bash
# Step 1: Load CodeSearchNet dataset
python3 1_load_codesearchnet.py

# Step 2: Extract rich metadata (27 features)
python3 2_extract_metadata_RICH.py

# Step 3: Generate synthetic queries WITH metadata
python3 3_generate_synthetic.py

# Step 3b: Generate synthetic queries WITHOUT metadata (baseline)
python3 3_generate_synthetic_NO_METADATA.py

# Step 4: Run three-way ablation comparison
python3 compare_THREE_WAY.py

# Step 5: Generate publication-quality figures
python3 generate_publication_figures.py
```

### 3. View Results

- **Publication materials**: See `publication/` directory
- **Figures**: `publication/figure*.pdf` and `publication/figure*.png`
- **Paper**: `publication/PAPER_ABLATION_STUDY.md`

## Methodology

### Metadata Schema (27 Features)

We extract non-invertible metadata across four categories:

**Query Linguistic (7 features)**:
- Query type, structure, question words, action verbs, domains, specificity, length

**Code Structural (7 features)**:
- Parameters, return statements, docstrings, LOC, complexity, nesting, function calls

**Code Semantic (8 features)**:
- Loops, conditionals, exception handling, comprehensions, lambdas, decorators, data structures

**Code Dependencies (4 features)**:
- Imports, stdlib usage, third-party libraries, specific modules

**Language (1 feature)**:
- Programming language (Python)

### Experimental Design

Three-way ablation study:

1. **Original**: Real queries from CodeSearchNet (ground truth)
2. **No-Metadata (Baseline)**: Generic LLM generation without metadata
3. **With-Metadata (Ours)**: Metadata-conditioned generation

## Results

| Metric | Original | No-Metadata | With-Metadata |
|--------|----------|-------------|---------------|
| Avg. Query Length | 290.6 | 75.0 | 190.4 |
| Question Words (%) | 43.4 | 100.0 | 39.6 |
| Code Terms (%) | 76.6 | 96.6 | 84.6 |
| Unique Action Verbs | 24 | 13 | 22 |

**Key Insight**: No-Metadata produces homogeneous, tutorial-style queries (100% question words, 75 chars). With-Metadata matches original distribution (39.6% question words, 190 chars, 92% vocabulary diversity).

## Publication Materials

All publication-ready materials are in the `publication/` directory:

- ✅ Complete paper (Markdown format)
- ✅ Publication-quality figures (PDF + PNG, 300 DPI)
- ✅ LaTeX-ready table
- ✅ Submission checklist

See `publication/README.md` for details.

## Requirements

- Python 3.8+
- OpenAI API key (for synthetic generation)
- Dependencies: `datasets`, `openai`, `matplotlib`, `seaborn`, `pandas`, `numpy`, `tqdm`

## License

MIT License - see LICENSE file for details.

## Citation

If you use this work, please cite:

```bibtex
@inproceedings{agarwal2026metadata,
  title={Reconstructing User Intent Without Prompts: A Metadata-Conditioned Blueprint for Synthetic Data in Enterprise Coding Agents},
  author={Agarwal, Jen and [Co-authors]},
  booktitle={International Conference on Learning Representations (ICLR)},
  year={2026}
}
```

## Contact

For questions or collaboration, please open an issue or contact the authors.

---

**Status**: Prepared for ICLR 2026 submission
**Last Updated**: 2026-02-08

