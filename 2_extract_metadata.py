"""
Step 2: Extract metadata from real queries
Metadata is non-invertible and captures high-level intent.
"""

import json
import re
from pathlib import Path
from tqdm import tqdm


class MetadataExtractor:
    """Extract metadata from code queries."""
    
    def classify_query_type(self, query: str) -> str:
        """Classify query type based on keywords."""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['how to', 'how do', 'how can']):
            return 'how_to'
        elif any(word in query_lower for word in ['what is', 'what does', 'what are']):
            return 'what_is'
        elif any(word in query_lower for word in ['why', 'reason', 'purpose']):
            return 'why'
        elif any(word in query_lower for word in ['implement', 'create', 'build', 'make']):
            return 'implement'
        else:
            return 'describe'
    
    def estimate_complexity(self, code: str) -> str:
        """Estimate code complexity based on length and structure."""
        lines = len(code.split('\n'))
        
        if lines < 10:
            return 'simple'
        elif lines < 30:
            return 'medium'
        else:
            return 'complex'
    
    def get_length_bin(self, text: str) -> str:
        """Categorize text length."""
        length = len(text)
        
        if length < 50:
            return 'short'
        elif length < 150:
            return 'medium'
        else:
            return 'long'
    
    def has_parameters(self, code: str) -> bool:
        """Check if function has parameters."""
        # Simple heuristic: look for def func(params)
        match = re.search(r'def\s+\w+\s*\(([^)]+)\)', code)
        if match:
            params = match.group(1).strip()
            return len(params) > 0 and params != 'self'
        return False
    
    def has_return(self, code: str) -> bool:
        """Check if function has return statement."""
        return 'return' in code
    
    def extract_metadata(self, item: dict) -> dict:
        """Extract all metadata from a query-code pair."""
        query = item['query']
        code = item['code']
        
        metadata = {
            'language': item['language'],
            'query_type': self.classify_query_type(query),
            'complexity': self.estimate_complexity(code),
            'query_length': self.get_length_bin(query),
            'has_parameters': self.has_parameters(code),
            'has_return': self.has_return(code),
        }
        
        return metadata


def main():
    # Load data
    with open('data/codesearchnet_python.json', 'r') as f:
        data = json.load(f)
    
    # Extract metadata
    extractor = MetadataExtractor()
    results = []
    
    print("Extracting metadata...")
    for item in tqdm(data):
        metadata = extractor.extract_metadata(item)
        results.append({
            'original_query': item['query'],  # Keep for evaluation
            'metadata': metadata,
        })
    
    # Save metadata
    output_path = 'data/metadata.json'
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✓ Extracted metadata from {len(results)} queries")
    print(f"✓ Saved to {output_path}")
    
    # Print statistics
    print("\n=== METADATA STATISTICS ===")
    query_types = [r['metadata']['query_type'] for r in results]
    print(f"Query types: {set(query_types)}")
    
    complexities = [r['metadata']['complexity'] for r in results]
    print(f"Complexities: {set(complexities)}")
    
    # Print example
    print("\n=== EXAMPLE ===")
    example = results[0]
    print(f"Original query: {example['original_query'][:80]}...")
    print(f"Metadata: {example['metadata']}")


if __name__ == "__main__":
    main()

