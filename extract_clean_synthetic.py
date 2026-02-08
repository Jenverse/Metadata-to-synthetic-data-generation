#!/usr/bin/env python3
"""
Extract clean synthetic dataset (query + code only).
Removes metadata and original queries for independent evaluation.
"""

import json

def main():
    # Load the full synthetic dataset
    print("Loading synthetic dataset...")
    with open('data/synthetic_queries_rich.json', 'r') as f:
        data = json.load(f)
    
    print(f"Loaded {len(data)} synthetic query-code pairs")
    
    # Extract only synthetic query and code
    clean_dataset = []
    for item in data:
        clean_dataset.append({
            'query': item['synthetic_query'],
            'code': item['synthetic_code']
        })
    
    # Save clean dataset
    output_path = 'data/synthetic_dataset_clean.json'
    with open(output_path, 'w') as f:
        json.dump(clean_dataset, f, indent=2)
    
    print(f"\n✓ Extracted {len(clean_dataset)} clean synthetic pairs")
    print(f"✓ Saved to {output_path}")
    
    # Print some examples
    print("\n=== SAMPLE SYNTHETIC QUERIES (Clean Dataset) ===\n")
    for i in range(min(5, len(clean_dataset))):
        print(f"{'='*60}")
        print(f"Example {i+1}:")
        print(f"\nQuery:")
        print(f"  {clean_dataset[i]['query'][:150]}...")
        print(f"\nCode:")
        print(f"  {clean_dataset[i]['code'][:200]}...")
        print()

if __name__ == '__main__':
    main()

