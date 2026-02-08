"""
Step 1: Load CodeSearchNet dataset (Python subset)
Downloads and saves real code queries for evaluation.
"""

import json
from pathlib import Path
from datasets import load_dataset
from tqdm import tqdm


def load_codesearchnet(language='python', split='train', max_samples=1000):
    """
    Load CodeSearchNet dataset.
    
    Args:
        language: Programming language (python, java, javascript, etc.)
        split: Dataset split (train, validation, test)
        max_samples: Maximum number of samples to load
        
    Returns:
        List of query-code pairs
    """
    print(f"Loading CodeSearchNet ({language}, {split})...")
    
    # Load dataset from HuggingFace
    dataset = load_dataset('code_search_net', language, split=split, trust_remote_code=True)
    
    # Extract queries and code
    data = []
    for i, item in enumerate(tqdm(dataset, total=min(len(dataset), max_samples))):
        if i >= max_samples:
            break
        
        # Extract relevant fields
        query = item['func_documentation_string']
        code = item['func_code_string']
        
        # Skip empty queries
        if not query or len(query.strip()) < 10:
            continue
        
        data.append({
            'query': query.strip(),
            'code': code.strip(),
            'func_name': item['func_name'],
            'language': language,
        })
    
    return data


def main():
    # Create data directory
    Path('data').mkdir(exist_ok=True)
    
    # Load data
    data = load_codesearchnet(
        language='python',
        split='train',
        max_samples=1000  # Start small for quick testing
    )
    
    # Save to file
    output_path = 'data/codesearchnet_python.json'
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\n✓ Loaded {len(data)} query-code pairs")
    print(f"✓ Saved to {output_path}")
    
    # Print example
    print("\n=== EXAMPLE ===")
    example = data[0]
    print(f"Query: {example['query'][:100]}...")
    print(f"Code: {example['code'][:100]}...")


if __name__ == "__main__":
    main()

