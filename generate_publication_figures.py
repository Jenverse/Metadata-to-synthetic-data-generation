#!/usr/bin/env python3
"""
Generate publication-quality figures for ICLR submission.
Uses academic styling with LaTeX fonts and colorblind-friendly palettes.
"""

import json
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from collections import Counter
import pandas as pd

# Configure matplotlib for publication quality
mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']
mpl.rcParams['font.size'] = 10
mpl.rcParams['axes.labelsize'] = 11
mpl.rcParams['axes.titlesize'] = 12
mpl.rcParams['xtick.labelsize'] = 9
mpl.rcParams['ytick.labelsize'] = 9
mpl.rcParams['legend.fontsize'] = 9
mpl.rcParams['figure.titlesize'] = 12
mpl.rcParams['figure.dpi'] = 300
mpl.rcParams['savefig.dpi'] = 300
mpl.rcParams['savefig.bbox'] = 'tight'
mpl.rcParams['savefig.pad_inches'] = 0.05
mpl.rcParams['axes.linewidth'] = 0.8
mpl.rcParams['grid.linewidth'] = 0.5
mpl.rcParams['lines.linewidth'] = 1.5
mpl.rcParams['patch.linewidth'] = 0.8
mpl.rcParams['xtick.major.width'] = 0.8
mpl.rcParams['ytick.major.width'] = 0.8

# Colorblind-friendly palette (from ColorBrewer)
COLORS = {
    'original': '#2166ac',      # Blue
    'no_metadata': '#d6604d',   # Red
    'with_metadata': '#4daf4a', # Green
}

def analyze_query_distribution(queries):
    """Analyze distribution of query characteristics."""
    stats = {
        'total': len(queries),
        'has_question_words': 0,
        'has_code_terms': 0,
        'action_verbs': Counter(),
        'question_words_found': Counter(),
        'code_terms_found': Counter(),
        'query_lengths': [len(q) for q in queries],
    }
    
    question_words = ['how', 'what', 'why', 'when', 'where', 'which', 'can', 'should', 'does', 'is', 'are']
    code_terms = ['function', 'method', 'class', 'variable', 'list', 'dict', 'dictionary', 'tuple', 'string', 
                  'return', 'loop', 'if', 'check', 'array', 'object', 'parameter', 'argument', 'value']
    action_verbs = ['create', 'add', 'remove', 'delete', 'update', 'get', 'set', 'find', 'search', 
                    'parse', 'validate', 'check', 'process', 'generate', 'convert', 'append', 
                    'insert', 'extract', 'filter', 'sort', 'merge', 'split', 'flatten', 'reverse']
    
    for query in queries:
        query_lower = query.lower()
        
        has_q = any(word in query_lower.split() for word in question_words)
        if has_q:
            stats['has_question_words'] += 1
            for word in question_words:
                if word in query_lower.split():
                    stats['question_words_found'][word] += 1
        
        has_code = any(term in query_lower for term in code_terms)
        if has_code:
            stats['has_code_terms'] += 1
            for term in code_terms:
                if term in query_lower:
                    stats['code_terms_found'][term] += 1
        
        for verb in action_verbs:
            if verb in query_lower:
                stats['action_verbs'][verb] += 1
    
    return stats

def calculate_distance_metrics(original_stats, comparison_stats):
    """Calculate absolute percentage difference from original."""
    return {
        'Question Words': abs(
            (original_stats['has_question_words']/original_stats['total']*100) -
            (comparison_stats['has_question_words']/comparison_stats['total']*100)
        ),
        'Code Terms': abs(
            (original_stats['has_code_terms']/original_stats['total']*100) -
            (comparison_stats['has_code_terms']/comparison_stats['total']*100)
        ),
        'Query Length': abs(
            np.mean(original_stats['query_lengths']) -
            np.mean(comparison_stats['query_lengths'])
        ) / np.mean(original_stats['query_lengths']) * 100,
        'Vocabulary\nDiversity': abs(
            len(original_stats['action_verbs']) -
            len(comparison_stats['action_verbs'])
        ) / len(original_stats['action_verbs']) * 100
    }

def figure1_distributional_comparison(original_stats, no_meta_stats, with_meta_stats):
    """Figure 1: Main distributional comparison (2-column width)."""
    fig, axes = plt.subplots(1, 2, figsize=(7, 2.5))
    
    # Panel A: Question Words & Code Terms
    ax = axes[0]
    metrics = ['Question\nWords', 'Code\nTerms']
    x = np.arange(len(metrics))
    width = 0.25
    
    original_vals = [
        original_stats['has_question_words']/original_stats['total']*100,
        original_stats['has_code_terms']/original_stats['total']*100
    ]
    no_meta_vals = [
        no_meta_stats['has_question_words']/no_meta_stats['total']*100,
        no_meta_stats['has_code_terms']/no_meta_stats['total']*100
    ]
    with_meta_vals = [
        with_meta_stats['has_question_words']/with_meta_stats['total']*100,
        with_meta_stats['has_code_terms']/with_meta_stats['total']*100
    ]
    
    ax.bar(x - width, original_vals, width, label='Original', 
           color=COLORS['original'], edgecolor='black', linewidth=0.5)
    ax.bar(x, no_meta_vals, width, label='No Metadata', 
           color=COLORS['no_metadata'], edgecolor='black', linewidth=0.5)
    ax.bar(x + width, with_meta_vals, width, label='With Metadata', 
           color=COLORS['with_metadata'], edgecolor='black', linewidth=0.5)
    
    ax.set_ylabel('Percentage (%)')
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 105)
    ax.legend(loc='upper right', frameon=True, edgecolor='black', fancybox=False)
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.text(-0.15, 1.05, '(a)', transform=ax.transAxes, fontsize=11, fontweight='bold')
    
    # Panel B: Query Length Distribution
    ax = axes[1]
    data_to_plot = [
        original_stats['query_lengths'],
        no_meta_stats['query_lengths'],
        with_meta_stats['query_lengths']
    ]
    
    bp = ax.boxplot(data_to_plot, widths=0.6, patch_artist=True,
                    showmeans=False, meanline=False,
                    boxprops=dict(linewidth=0.8),
                    whiskerprops=dict(linewidth=0.8),
                    capprops=dict(linewidth=0.8),
                    medianprops=dict(linewidth=1.2, color='black'))
    
    colors = [COLORS['original'], COLORS['no_metadata'], COLORS['with_metadata']]
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_edgecolor('black')
        patch.set_linewidth(0.8)
    
    ax.set_xticklabels(['Original', 'No\nMetadata', 'With\nMetadata'])
    ax.set_ylabel('Query Length (characters)')
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.text(-0.15, 1.05, '(b)', transform=ax.transAxes, fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('publication/figure1_distributional_comparison.pdf', format='pdf', dpi=300)
    plt.savefig('publication/figure1_distributional_comparison.png', format='png', dpi=300)
    plt.close()
    print("✓ Generated Figure 1: Distributional Comparison")

def figure2_distance_from_original(original_stats, no_meta_stats, with_meta_stats):
    """Figure 2: Distance from original distribution (single column width)."""
    fig, ax = plt.subplots(figsize=(3.5, 3))

    no_meta_dist = calculate_distance_metrics(original_stats, no_meta_stats)
    with_meta_dist = calculate_distance_metrics(original_stats, with_meta_stats)

    metrics = list(no_meta_dist.keys())
    x = np.arange(len(metrics))
    width = 0.35

    bars1 = ax.bar(x - width/2, list(no_meta_dist.values()), width,
                   label='No Metadata', color=COLORS['no_metadata'],
                   edgecolor='black', linewidth=0.5)
    bars2 = ax.bar(x + width/2, list(with_meta_dist.values()), width,
                   label='With Metadata', color=COLORS['with_metadata'],
                   edgecolor='black', linewidth=0.5)

    ax.set_ylabel('Absolute Difference from Original (%)')
    ax.set_xticks(x)
    ax.set_xticklabels(metrics, rotation=0, ha='center')
    ax.legend(loc='upper right', frameon=True, edgecolor='black', fancybox=False)
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_ylim(0, max(max(no_meta_dist.values()), max(with_meta_dist.values())) * 1.15)

    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}', ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.savefig('publication/figure2_distance_from_original.pdf', format='pdf', dpi=300)
    plt.savefig('publication/figure2_distance_from_original.png', format='png', dpi=300)
    plt.close()
    print("✓ Generated Figure 2: Distance from Original")

def figure3_vocabulary_diversity(original_stats, no_meta_stats, with_meta_stats):
    """Figure 3: Vocabulary diversity comparison (single column width)."""
    fig, ax = plt.subplots(figsize=(3.5, 2.8))

    metrics = ['Action\nVerbs', 'Question\nWords', 'Code\nTerms']
    x = np.arange(len(metrics))
    width = 0.25

    original_vals = [
        len(original_stats['action_verbs']),
        len(original_stats['question_words_found']),
        len(original_stats['code_terms_found'])
    ]
    no_meta_vals = [
        len(no_meta_stats['action_verbs']),
        len(no_meta_stats['question_words_found']),
        len(no_meta_stats['code_terms_found'])
    ]
    with_meta_vals = [
        len(with_meta_stats['action_verbs']),
        len(with_meta_stats['question_words_found']),
        len(with_meta_stats['code_terms_found'])
    ]

    ax.bar(x - width, original_vals, width, label='Original',
           color=COLORS['original'], edgecolor='black', linewidth=0.5)
    ax.bar(x, no_meta_vals, width, label='No Metadata',
           color=COLORS['no_metadata'], edgecolor='black', linewidth=0.5)
    ax.bar(x + width, with_meta_vals, width, label='With Metadata',
           color=COLORS['with_metadata'], edgecolor='black', linewidth=0.5)

    ax.set_ylabel('Unique Count')
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.legend(loc='upper right', frameon=True, edgecolor='black', fancybox=False)
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)

    # Add value labels
    for i, (o, n, w) in enumerate(zip(original_vals, no_meta_vals, with_meta_vals)):
        ax.text(i - width, o, str(o), ha='center', va='bottom', fontsize=8)
        ax.text(i, n, str(n), ha='center', va='bottom', fontsize=8)
        ax.text(i + width, w, str(w), ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.savefig('publication/figure3_vocabulary_diversity.pdf', format='pdf', dpi=300)
    plt.savefig('publication/figure3_vocabulary_diversity.png', format='png', dpi=300)
    plt.close()
    print("✓ Generated Figure 3: Vocabulary Diversity")

def create_summary_table(original_stats, no_meta_stats, with_meta_stats):
    """Create LaTeX-ready summary table."""
    data = {
        'Metric': [
            'Total Queries',
            'Avg. Query Length (chars)',
            'Question Words (\\%)',
            'Code Terms (\\%)',
            'Unique Action Verbs',
            'Unique Question Words',
            'Unique Code Terms'
        ],
        'Original': [
            500,
            f"{np.mean(original_stats['query_lengths']):.1f}",
            f"{(original_stats['has_question_words']/original_stats['total']*100):.1f}",
            f"{(original_stats['has_code_terms']/original_stats['total']*100):.1f}",
            len(original_stats['action_verbs']),
            len(original_stats['question_words_found']),
            len(original_stats['code_terms_found'])
        ],
        'No Metadata': [
            500,
            f"{np.mean(no_meta_stats['query_lengths']):.1f}",
            f"{(no_meta_stats['has_question_words']/no_meta_stats['total']*100):.1f}",
            f"{(no_meta_stats['has_code_terms']/no_meta_stats['total']*100):.1f}",
            len(no_meta_stats['action_verbs']),
            len(no_meta_stats['question_words_found']),
            len(no_meta_stats['code_terms_found'])
        ],
        'With Metadata': [
            500,
            f"{np.mean(with_meta_stats['query_lengths']):.1f}",
            f"{(with_meta_stats['has_question_words']/with_meta_stats['total']*100):.1f}",
            f"{(with_meta_stats['has_code_terms']/with_meta_stats['total']*100):.1f}",
            len(with_meta_stats['action_verbs']),
            len(with_meta_stats['question_words_found']),
            len(with_meta_stats['code_terms_found'])
        ]
    }

    df = pd.DataFrame(data)

    # Save as CSV
    df.to_csv('publication/table1_summary_statistics.csv', index=False)

    # Generate LaTeX table
    latex_table = df.to_latex(index=False, escape=False,
                              column_format='l|c|c|c',
                              caption='Distributional statistics comparison across three conditions.',
                              label='tab:summary_stats')

    with open('publication/table1_summary_statistics.tex', 'w') as f:
        f.write(latex_table)

    print("✓ Generated Table 1: Summary Statistics (CSV + LaTeX)")

def main():
    import os
    os.makedirs('publication', exist_ok=True)

    print("="*80)
    print("GENERATING PUBLICATION-QUALITY FIGURES FOR ICLR SUBMISSION")
    print("="*80)
    print()

    # Load datasets
    print("Loading datasets...")
    with open('data/codesearchnet_python.json', 'r') as f:
        original_data = json.load(f)[:500]
    with open('data/synthetic_queries_NO_METADATA.json', 'r') as f:
        no_meta_data = json.load(f)
    with open('data/synthetic_dataset_clean.json', 'r') as f:
        with_meta_data = json.load(f)

    original_queries = [item['query'] for item in original_data]
    no_meta_queries = [item['query'] for item in no_meta_data]
    with_meta_queries = [item['query'] for item in with_meta_data]

    # Analyze
    print("Analyzing distributions...")
    original_stats = analyze_query_distribution(original_queries)
    no_meta_stats = analyze_query_distribution(no_meta_queries)
    with_meta_stats = analyze_query_distribution(with_meta_queries)

    # Generate figures
    print("\nGenerating publication figures...")
    figure1_distributional_comparison(original_stats, no_meta_stats, with_meta_stats)
    figure2_distance_from_original(original_stats, no_meta_stats, with_meta_stats)
    figure3_vocabulary_diversity(original_stats, no_meta_stats, with_meta_stats)
    create_summary_table(original_stats, no_meta_stats, with_meta_stats)

    print("\n" + "="*80)
    print("PUBLICATION MATERIALS GENERATED!")
    print("="*80)
    print("\nAll figures saved in publication/ directory:")
    print("  • figure1_distributional_comparison.pdf/.png")
    print("  • figure2_distance_from_original.pdf/.png")
    print("  • figure3_vocabulary_diversity.pdf/.png")
    print("  • table1_summary_statistics.csv/.tex")

if __name__ == '__main__':
    main()


