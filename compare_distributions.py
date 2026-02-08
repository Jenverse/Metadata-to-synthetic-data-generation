#!/usr/bin/env python3
"""
Compare distributions between original and synthetic datasets.
Fair comparison: 500 original vs 500 synthetic queries.
"""

import json
from collections import Counter

def analyze_query_distribution(queries, label):
    """Analyze distribution of query characteristics."""
    stats = {
        'label': label,
        'total': len(queries),
        'has_question_words': 0,
        'has_code_terms': 0,
        'action_verbs': Counter(),
        'question_words_found': Counter(),
        'code_terms_found': Counter(),
    }
    
    question_words = ['how', 'what', 'why', 'when', 'where', 'which', 'can', 'should', 'does', 'is', 'are']
    code_terms = ['function', 'method', 'class', 'variable', 'list', 'dict', 'dictionary', 'tuple', 'string', 
                  'return', 'loop', 'if', 'check', 'array', 'object', 'parameter', 'argument', 'value']
    action_verbs = ['create', 'add', 'remove', 'delete', 'update', 'get', 'set', 'find', 'search', 
                    'parse', 'validate', 'check', 'process', 'generate', 'convert', 'append', 
                    'insert', 'extract', 'filter', 'sort', 'merge', 'split']
    
    for query in queries:
        query_lower = query.lower()
        
        # Check for question words
        has_q = False
        for word in question_words:
            if word in query_lower.split():  # Word boundary check
                stats['question_words_found'][word] += 1
                has_q = True
        if has_q:
            stats['has_question_words'] += 1
        
        # Check for code terms
        has_code = False
        for term in code_terms:
            if term in query_lower:
                stats['code_terms_found'][term] += 1
                has_code = True
        if has_code:
            stats['has_code_terms'] += 1
        
        # Count action verbs
        for verb in action_verbs:
            if verb in query_lower:
                stats['action_verbs'][verb] += 1
    
    return stats

def print_comparison(original_stats, synthetic_stats):
    """Print side-by-side comparison."""
    print("\n" + "="*80)
    print("DISTRIBUTION COMPARISON: ORIGINAL vs SYNTHETIC")
    print("="*80)
    
    print(f"\n{'Metric':<40} {'Original':<20} {'Synthetic':<20}")
    print("-"*80)
    
    # Total
    print(f"{'Total Queries':<40} {original_stats['total']:<20} {synthetic_stats['total']:<20}")
    
    # Question words
    orig_q_pct = (original_stats['has_question_words'] / original_stats['total']) * 100
    synth_q_pct = (synthetic_stats['has_question_words'] / synthetic_stats['total']) * 100
    print(f"{'Has Question Words':<40} {original_stats['has_question_words']} ({orig_q_pct:.1f}%){'':<8} {synthetic_stats['has_question_words']} ({synth_q_pct:.1f}%)")
    
    # Code terms
    orig_c_pct = (original_stats['has_code_terms'] / original_stats['total']) * 100
    synth_c_pct = (synthetic_stats['has_code_terms'] / synthetic_stats['total']) * 100
    print(f"{'Has Code Terms':<40} {original_stats['has_code_terms']} ({orig_c_pct:.1f}%){'':<8} {synthetic_stats['has_code_terms']} ({synth_c_pct:.1f}%)")
    
    # Top question words
    print(f"\n{'TOP QUESTION WORDS':<40} {'Original':<20} {'Synthetic':<20}")
    print("-"*80)
    all_q_words = set(original_stats['question_words_found'].keys()) | set(synthetic_stats['question_words_found'].keys())
    for word in sorted(all_q_words, key=lambda w: original_stats['question_words_found'][w] + synthetic_stats['question_words_found'][w], reverse=True)[:10]:
        orig_count = original_stats['question_words_found'][word]
        synth_count = synthetic_stats['question_words_found'][word]
        orig_pct = (orig_count / original_stats['total']) * 100
        synth_pct = (synth_count / synthetic_stats['total']) * 100
        print(f"  {word:<38} {orig_count} ({orig_pct:.1f}%){'':<10} {synth_count} ({synth_pct:.1f}%)")
    
    # Top code terms
    print(f"\n{'TOP CODE TERMS':<40} {'Original':<20} {'Synthetic':<20}")
    print("-"*80)
    all_code_terms = set(original_stats['code_terms_found'].keys()) | set(synthetic_stats['code_terms_found'].keys())
    for term in sorted(all_code_terms, key=lambda t: original_stats['code_terms_found'][t] + synthetic_stats['code_terms_found'][t], reverse=True)[:10]:
        orig_count = original_stats['code_terms_found'][term]
        synth_count = synthetic_stats['code_terms_found'][term]
        orig_pct = (orig_count / original_stats['total']) * 100
        synth_pct = (synth_count / synthetic_stats['total']) * 100
        print(f"  {term:<38} {orig_count} ({orig_pct:.1f}%){'':<10} {synth_count} ({synth_pct:.1f}%)")
    
    # Top action verbs
    print(f"\n{'TOP ACTION VERBS':<40} {'Original':<20} {'Synthetic':<20}")
    print("-"*80)
    all_verbs = set(original_stats['action_verbs'].keys()) | set(synthetic_stats['action_verbs'].keys())
    for verb in sorted(all_verbs, key=lambda v: original_stats['action_verbs'][v] + synthetic_stats['action_verbs'][v], reverse=True)[:15]:
        orig_count = original_stats['action_verbs'][verb]
        synth_count = synthetic_stats['action_verbs'][verb]
        orig_pct = (orig_count / original_stats['total']) * 100
        synth_pct = (synth_count / synthetic_stats['total']) * 100
        print(f"  {verb:<38} {orig_count} ({orig_pct:.1f}%){'':<10} {synth_count} ({synth_pct:.1f}%)")

def main():
    # Load original dataset (first 500 only)
    print("Loading original dataset...")
    with open('data/codesearchnet_python.json', 'r') as f:
        original_data = json.load(f)
    
    # Take only first 500
    original_data = original_data[:500]
    original_queries = [item['query'] for item in original_data]
    print(f"Loaded {len(original_queries)} original queries")
    
    # Load synthetic dataset
    print("Loading synthetic dataset...")
    with open('data/synthetic_dataset_clean.json', 'r') as f:
        synthetic_data = json.load(f)
    
    synthetic_queries = [item['query'] for item in synthetic_data]
    print(f"Loaded {len(synthetic_queries)} synthetic queries")
    
    # Analyze both
    print("\nAnalyzing distributions...")
    original_stats = analyze_query_distribution(original_queries, "Original")
    synthetic_stats = analyze_query_distribution(synthetic_queries, "Synthetic")
    
    # Print comparison
    print_comparison(original_stats, synthetic_stats)
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)

if __name__ == '__main__':
    main()

