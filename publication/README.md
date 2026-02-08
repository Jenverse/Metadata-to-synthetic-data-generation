# Publication Materials for ICLR Submission

## Overview

This directory contains publication-ready materials for the paper:

**"Reconstructing User Intent Without Prompts: A Metadata-Conditioned Blueprint for Synthetic Data in Enterprise Coding Agents"**

All figures are generated in both PDF (vector) and PNG (raster) formats at 300 DPI for print quality.

---

## Files Included

### 📄 Main Paper
- **`PAPER_ABLATION_STUDY.md`** - Complete paper in Markdown format
  - Ready for conversion to LaTeX or submission platforms
  - Includes abstract, methodology, results, discussion, and references
  - Contains appendices with detailed metadata definitions and prompts

### 📊 Figures (PDF + PNG)

**Figure 1: Distributional Comparison** (`figure1_distributional_comparison.pdf/.png`)
- Two-panel figure (2-column width: 7 inches)
- Panel (a): Question words and code terms percentage comparison
- Panel (b): Query length distribution (boxplot)
- **Use in**: Results section, main comparison

**Figure 2: Distance from Original** (`figure2_distance_from_original.pdf/.png`)
- Single-column width (3.5 inches)
- Shows absolute percentage difference across four metrics
- **Use in**: Results section, ablation study proof
- **Key finding**: 74% average reduction in distributional distance

**Figure 3: Vocabulary Diversity** (`figure3_vocabulary_diversity.pdf/.png`)
- Single-column width (3.5 inches)
- Compares unique counts of action verbs, question words, and code terms
- **Use in**: Results section, diversity analysis
- **Key finding**: 92% vocabulary diversity preservation

### 📋 Tables

**Table 1: Summary Statistics** 
- `table1_summary_statistics.csv` - CSV format for reference
- `table1_summary_statistics.tex` - LaTeX format ready for insertion
- **Use in**: Results section, main comparison table

---

## Figure Specifications

All figures follow academic publication standards:

- **Fonts**: Times New Roman (serif) for readability
- **Font sizes**: 
  - Axis labels: 11pt
  - Tick labels: 9pt
  - Legend: 9pt
- **Colors**: Colorblind-friendly palette (ColorBrewer)
  - Original: Blue (#2166ac)
  - No Metadata: Red (#d6604d)
  - With Metadata: Green (#4daf4a)
- **Resolution**: 300 DPI (print quality)
- **Formats**: 
  - PDF (vector) - recommended for LaTeX submissions
  - PNG (raster) - for online platforms
- **Line widths**: 0.8pt for axes, 1.5pt for data lines
- **Grid**: Subtle dashed lines (alpha=0.3) for readability

---

## How to Use in Your Paper

### For LaTeX Submissions

1. **Include figures**:
```latex
\begin{figure}[t]
  \centering
  \includegraphics[width=\textwidth]{figure1_distributional_comparison.pdf}
  \caption{Distributional comparison across three conditions. (a) Percentage of queries containing question words and code terms. With-Metadata closely matches Original distribution, while No-Metadata shows significant deviation (100\% question words). (b) Query length distribution. No-Metadata produces significantly shorter queries (median 75 chars) compared to Original (median 290 chars), while With-Metadata achieves intermediate length (median 190 chars) closer to enterprise patterns.}
  \label{fig:distributional_comparison}
\end{figure}
```

2. **Include table**:
```latex
\input{table1_summary_statistics.tex}
```

3. **Reference in text**:
```latex
As shown in Figure~\ref{fig:distributional_comparison}, our metadata-conditioned approach...
Table~\ref{tab:summary_stats} presents the complete distributional statistics...
```

### For Markdown/Online Platforms

Use PNG versions:
```markdown
![Distributional Comparison](figure1_distributional_comparison.png)
*Figure 1: Distributional comparison across three conditions.*
```

---

## Key Numbers to Cite

Use these specific numbers in your paper:

- **74% reduction** in distributional distance from original queries
- **92% preservation** of vocabulary diversity (action verbs)
- **100% question words** in No-Metadata baseline (vs. 43.4% in original)
- **75 characters** average query length for No-Metadata (vs. 290.6 for original)
- **3.8% difference** in question word distribution (With-Metadata vs. Original)
- **22/24 unique action verbs** preserved (With-Metadata)
- **13/24 unique action verbs** in No-Metadata (46% loss)

---

## Regenerating Figures

If you need to modify the figures:

1. Edit `generate_publication_figures.py` in the parent directory
2. Run: `python3 generate_publication_figures.py`
3. Figures will be regenerated in this directory

---

## Citation Format

If using this work, cite as:

```bibtex
@inproceedings{agarwal2026metadata,
  title={Reconstructing User Intent Without Prompts: A Metadata-Conditioned Blueprint for Synthetic Data in Enterprise Coding Agents},
  author={Agarwal, Jen and [Co-authors]},
  booktitle={International Conference on Learning Representations (ICLR)},
  year={2026}
}
```

---

## Quality Checklist

Before submission, verify:

- [ ] All figures are 300 DPI or higher
- [ ] PDF versions are vector graphics (scalable)
- [ ] Colors are distinguishable in grayscale (print test)
- [ ] Font sizes are readable at publication scale
- [ ] Figure captions are descriptive and self-contained
- [ ] All numbers in text match figures/tables
- [ ] LaTeX table compiles without errors
- [ ] References are properly formatted

---

## Contact

For questions about these materials, refer to the main paper or contact the authors.

**Generated**: 2026-02-08  
**Tool**: Publication figure generator (Python/Matplotlib)  
**Style**: Academic publication standard (ICLR format)

