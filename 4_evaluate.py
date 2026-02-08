"""
Step 4: Evaluate distributional similarity
Compare real vs synthetic queries on multiple metrics.
"""

import json
import numpy as np
from scipy import stats
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns


class DistributionalEvaluator:
    """Evaluate distributional similarity between real and synthetic queries."""
    
    def __init__(self, real_data, synthetic_data):
        self.real_queries = [item['original_query'] for item in real_data]
        self.synthetic_queries = [item['synthetic_query'] for item in synthetic_data]
    
    def compute_length_distribution(self):
        """Compare query length distributions."""
        real_lengths = [len(q) for q in self.real_queries]
        synthetic_lengths = [len(q) for q in self.synthetic_queries]
        
        # KS-test
        ks_stat, p_value = stats.ks_2samp(real_lengths, synthetic_lengths)
        
        return {
            'ks_statistic': ks_stat,
            'p_value': p_value,
            'real_mean': np.mean(real_lengths),
            'synthetic_mean': np.mean(synthetic_lengths),
            'real_std': np.std(real_lengths),
            'synthetic_std': np.std(synthetic_lengths),
        }
    
    def compute_vocabulary_overlap(self):
        """Compute vocabulary overlap (Jaccard similarity)."""
        real_vocab = set(' '.join(self.real_queries).lower().split())
        synthetic_vocab = set(' '.join(self.synthetic_queries).lower().split())
        
        intersection = len(real_vocab & synthetic_vocab)
        union = len(real_vocab | synthetic_vocab)
        
        jaccard = intersection / union if union > 0 else 0
        
        return {
            'jaccard_similarity': jaccard,
            'real_vocab_size': len(real_vocab),
            'synthetic_vocab_size': len(synthetic_vocab),
            'overlap_size': intersection,
        }
    
    def compute_diversity(self, queries):
        """Compute diversity using distinct n-grams."""
        all_bigrams = []
        for query in queries:
            words = query.lower().split()
            bigrams = [f"{words[i]} {words[i+1]}" for i in range(len(words)-1)]
            all_bigrams.extend(bigrams)
        
        if len(all_bigrams) == 0:
            return 0.0
        
        distinct_ratio = len(set(all_bigrams)) / len(all_bigrams)
        return distinct_ratio
    
    def plot_length_distribution(self, output_path='results/length_distribution.png'):
        """Plot length distribution comparison."""
        real_lengths = [len(q) for q in self.real_queries]
        synthetic_lengths = [len(q) for q in self.synthetic_queries]
        
        plt.figure(figsize=(10, 6))
        
        plt.hist(real_lengths, bins=30, alpha=0.5, label='Real', color='blue')
        plt.hist(synthetic_lengths, bins=30, alpha=0.5, label='Synthetic', color='orange')
        
        plt.xlabel('Query Length (characters)')
        plt.ylabel('Frequency')
        plt.title('Query Length Distribution: Real vs Synthetic')
        plt.legend()
        plt.grid(alpha=0.3)
        
        Path(output_path).parent.mkdir(exist_ok=True)
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved plot to {output_path}")
    
    def evaluate_all(self):
        """Run all evaluations."""
        results = {}
        
        print("\n=== EVALUATION RESULTS ===\n")
        
        # Length distribution
        length_results = self.compute_length_distribution()
        results['length_distribution'] = length_results
        
        print("1. Length Distribution:")
        print(f"   KS-test p-value: {length_results['p_value']:.4f}", end='')
        if length_results['p_value'] > 0.05:
            print(" ✓ (distributions match)")
        else:
            print(" ✗ (distributions differ)")
        print(f"   Real mean: {length_results['real_mean']:.1f} chars")
        print(f"   Synthetic mean: {length_results['synthetic_mean']:.1f} chars")
        
        # Vocabulary overlap
        vocab_results = self.compute_vocabulary_overlap()
        results['vocabulary'] = vocab_results
        
        print(f"\n2. Vocabulary Overlap:")
        print(f"   Jaccard similarity: {vocab_results['jaccard_similarity']:.3f}", end='')
        if vocab_results['jaccard_similarity'] > 0.5:
            print(" ✓ (high overlap)")
        else:
            print(" ✗ (low overlap)")
        
        # Diversity
        real_diversity = self.compute_diversity(self.real_queries)
        synthetic_diversity = self.compute_diversity(self.synthetic_queries)
        results['diversity'] = {
            'real_distinct_2': real_diversity,
            'synthetic_distinct_2': synthetic_diversity,
        }
        
        print(f"\n3. Diversity (distinct-2):")
        print(f"   Real: {real_diversity:.3f}")
        print(f"   Synthetic: {synthetic_diversity:.3f}", end='')
        if abs(real_diversity - synthetic_diversity) < 0.1:
            print(" ✓ (similar diversity)")
        else:
            print(" ✗ (different diversity)")
        
        # Plot
        self.plot_length_distribution()
        
        return results


def main():
    # Load data
    with open('data/metadata.json', 'r') as f:
        real_data = json.load(f)

    with open('data/synthetic_queries_rich.json', 'r') as f:
        synthetic_data = json.load(f)

    # Limit to same number of samples
    num_samples = min(len(real_data), len(synthetic_data))
    real_data = real_data[:num_samples]
    synthetic_data = synthetic_data[:num_samples]

    print(f"Comparing {num_samples} real vs synthetic queries...")
    
    # Evaluate
    evaluator = DistributionalEvaluator(real_data, synthetic_data)
    results = evaluator.evaluate_all()
    
    # Save results
    output_path = 'data/evaluation_results.json'
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✓ Saved detailed results to {output_path}")
    
    # Conclusion
    print("\n" + "="*50)
    print("CONCLUSION:")
    if results['length_distribution']['p_value'] > 0.05 and results['vocabulary']['jaccard_similarity'] > 0.5:
        print("✓ Synthetic queries are distributionally similar to real queries!")
        print("✓ Metadata-conditioned generation WORKS.")
    else:
        print("⚠ Some distributional differences detected.")
        print("  Consider: more metadata features, better prompts, or larger sample size.")


if __name__ == "__main__":
    main()

