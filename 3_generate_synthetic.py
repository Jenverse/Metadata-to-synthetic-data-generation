"""
Step 3: Generate synthetic queries from metadata only
Uses LLM API to generate queries conditioned on metadata.
"""

import json
import os
from pathlib import Path
from tqdm import tqdm
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class SyntheticQueryGenerator:
    """Generate synthetic queries from metadata."""
    
    def __init__(self, provider='openai', model=None):
        """
        Initialize generator.
        
        Args:
            provider: 'openai' or 'anthropic'
            model: Model name (default: gpt-4o-mini for cost efficiency)
        """
        self.provider = provider
        
        if provider == 'openai':
            import openai
            self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
            self.model = model or 'gpt-4o-mini'  # Cheaper for testing
        else:
            raise ValueError(f"Provider {provider} not implemented yet")
    
    def create_prompt(self, metadata: dict) -> str:
        """Create generation prompt from RICH metadata (27 features)."""

        # Build a detailed prompt using all metadata features
        prompt = f"""Generate a realistic Python function with docstring that matches these characteristics:

QUERY/DOCSTRING CHARACTERISTICS:
- Type: {metadata['query_type']} ({metadata['query_structure']})
- Has question word: {metadata.get('has_question_word', False)}
- Action verbs: {', '.join(metadata.get('action_verbs', [])) or 'none'}
- Domain: {', '.join(metadata.get('domains', [])) or 'general'}
- Specificity: {metadata.get('specificity', 'moderate')}
- Length: approximately {metadata.get('query_length_tokens', 15)} words

CODE CHARACTERISTICS:
- Parameters: {metadata['num_parameters']}
- Returns value: {metadata['has_return']}
- Lines of code: {metadata.get('lines_of_code', 10)}
- Complexity: {metadata.get('cyclomatic_complexity', 1)} (cyclomatic)
- Nesting depth: {metadata.get('max_nesting_depth', 1)}

CODE FEATURES:
- Has loops: {metadata.get('has_loops', False)} {f"({', '.join(metadata.get('loop_types', []))})" if metadata.get('loop_types') else ''}
- Has conditionals: {metadata.get('has_conditionals', False)}
- Has exception handling: {metadata.get('has_exception_handling', False)}
- Data structures: {', '.join(metadata.get('data_structures_used', [])) or 'none'}
- Uses stdlib: {metadata.get('uses_stdlib', False)} {f"({', '.join(metadata.get('stdlib_modules', [])[:3])})" if metadata.get('stdlib_modules') else ''}

Generate a complete Python function with:
1. A docstring that matches the query characteristics
2. Code implementation that matches the code characteristics

Format:
```python
def function_name(params):
    \"\"\"Docstring here.\"\"\"
    # implementation
```

Make it realistic and natural, like a real developer wrote it.
"""
        return prompt
    
    def generate_query_and_code(self, metadata: dict) -> dict:
        """Generate synthetic query (docstring) and code from metadata."""
        prompt = self.create_prompt(metadata)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that generates realistic Python functions with docstrings."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=500  # Increased for code generation
            )

            content = response.choices[0].message.content.strip()

            # Parse the response to extract docstring and code
            # Look for docstring in triple quotes
            import re

            # Extract code block
            code_match = re.search(r'```python\n(.*?)\n```', content, re.DOTALL)
            if code_match:
                full_code = code_match.group(1)
            else:
                # If no code block markers, use the whole content
                full_code = content

            # Extract docstring from the code
            docstring_match = re.search(r'"""(.*?)"""', full_code, re.DOTALL)
            if docstring_match:
                query = docstring_match.group(1).strip()
            else:
                # Fallback: try single quotes
                docstring_match = re.search(r"'''(.*?)'''", full_code, re.DOTALL)
                if docstring_match:
                    query = docstring_match.group(1).strip()
                else:
                    # No docstring found, use first line as query
                    query = full_code.split('\n')[0].strip()

            return {
                'query': query,
                'code': full_code
            }

        except Exception as e:
            print(f"Error: {e}")
            return None


def main():
    # Check for API key
    if not os.getenv('OPENAI_API_KEY'):
        print("ERROR: OPENAI_API_KEY not found in environment")
        print("Please create a .env file with: OPENAI_API_KEY=your_key_here")
        return

    # Load RICH metadata
    print("Loading rich metadata...")
    with open('data/metadata_rich.json', 'r') as f:
        data = json.load(f)

    print(f"Loaded {len(data)} items with {len(data[0]['metadata'])} features each")

    # Check if we have existing results to continue from
    existing_results = []
    output_path = 'data/synthetic_queries_rich.json'
    if os.path.exists(output_path):
        with open(output_path, 'r') as f:
            existing_results = json.load(f)
        print(f"Found {len(existing_results)} existing synthetic queries")

    # Determine which samples to generate
    start_idx = len(existing_results)
    TARGET_TOTAL = 500
    BATCH_SIZE = 50

    if start_idx >= TARGET_TOTAL:
        print(f"Already have {start_idx} queries. Target is {TARGET_TOTAL}. Nothing to do!")
        return

    end_idx = min(start_idx + BATCH_SIZE, TARGET_TOTAL, len(data))
    data_batch = data[start_idx:end_idx]

    print(f"\n{'='*60}")
    print(f"BATCH GENERATION:")
    print(f"  Already generated: {start_idx}")
    print(f"  This batch: {start_idx} → {end_idx} ({len(data_batch)} queries)")
    print(f"  Target total: {TARGET_TOTAL}")
    print(f"  Remaining after this: {TARGET_TOTAL - end_idx}")
    print(f"{'='*60}\n")

    # Generate synthetic queries for this batch
    generator = SyntheticQueryGenerator()
    batch_results = []

    print(f"Generating {len(data_batch)} synthetic query-code pairs using RICH metadata...")
    print("(This may take a few minutes depending on API rate limits)")
    print(f"Estimated cost: ~${len(data_batch) * 0.001:.2f} using gpt-4o-mini\n")

    for item in tqdm(data_batch):
        metadata = item['metadata']
        result = generator.generate_query_and_code(metadata)

        if result:
            batch_results.append({
                'original_query': item['original_query'],
                'synthetic_query': result['query'],
                'synthetic_code': result['code'],
                'metadata': metadata,
            })

    # Combine with existing results
    all_results = existing_results + batch_results

    # Save combined results
    with open(output_path, 'w') as f:
        json.dump(all_results, f, indent=2)

    print(f"\n✓ Generated {len(batch_results)} NEW synthetic query-code pairs")
    print(f"✓ Total now: {len(all_results)} / {TARGET_TOTAL}")
    print(f"✓ Saved to {output_path}")

    if len(all_results) < TARGET_TOTAL:
        remaining = TARGET_TOTAL - len(all_results)
        batches_remaining = (remaining + BATCH_SIZE - 1) // BATCH_SIZE
        print(f"\n⚠ Need {remaining} more queries ({batches_remaining} more batches of {BATCH_SIZE})")
        print(f"   Run this script {batches_remaining} more time(s) to reach {TARGET_TOTAL}")
    else:
        print(f"\n🎉 COMPLETE! Generated all {TARGET_TOTAL} synthetic queries!")

    # Print examples from this batch
    if batch_results:
        print("\n=== EXAMPLES FROM THIS BATCH ===")
        for i in range(min(2, len(batch_results))):
            print(f"\n{'='*60}")
            print(f"Example {i+1}:")
            print(f"\nOriginal Query:")
            print(f"  {batch_results[i]['original_query'][:100]}...")
            print(f"\nSynthetic Query:")
            print(f"  {batch_results[i]['synthetic_query'][:100]}...")
            print(f"\nSynthetic Code:")
            print(f"  {batch_results[i]['synthetic_code'][:150]}...")
            print(f"\nMetadata features: {len(batch_results[i]['metadata'])}")


if __name__ == "__main__":
    main()

