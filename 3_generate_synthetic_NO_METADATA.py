#!/usr/bin/env python3
"""
Generate synthetic queries WITHOUT metadata (baseline/control).
This proves that metadata is essential for realistic query generation.
"""

import json
import os
from tqdm import tqdm
from dotenv import load_dotenv

load_dotenv()

class SyntheticQueryGeneratorNoMetadata:
    """Generate synthetic queries using ONLY generic prompts (no metadata)."""
    
    def __init__(self, provider='openai', model=None):
        self.provider = provider
        
        if provider == 'openai':
            import openai
            self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
            self.model = model or 'gpt-4o-mini'
    
    def create_generic_prompt(self):
        """Create a generic prompt WITHOUT any metadata."""
        prompt = """Generate a realistic Python coding query and corresponding code.

The query should be something a developer might ask when looking for code help.
The code should be a Python function that addresses the query.

Return ONLY a JSON object with this format:
{
  "query": "the natural language query",
  "code": "the Python code"
}

Do not include any explanation, just the JSON."""
        
        return prompt
    
    def generate_query_and_code(self):
        """Generate synthetic query and code WITHOUT metadata."""
        prompt = self.create_generic_prompt()
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful coding assistant that generates realistic Python coding queries and code examples."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,  # Higher temperature for diversity
                max_tokens=500
            )
            
            content = response.choices[0].message.content.strip()
            
            # Parse JSON
            if content.startswith('```json'):
                content = content.split('```json')[1].split('```')[0].strip()
            elif content.startswith('```'):
                content = content.split('```')[1].split('```')[0].strip()
            
            result = json.loads(content)
            return result
            
        except Exception as e:
            print(f"Error generating: {e}")
            return None

def main():
    # Check for existing results
    output_path = 'data/synthetic_queries_NO_METADATA.json'
    existing_results = []
    
    if os.path.exists(output_path):
        with open(output_path, 'r') as f:
            existing_results = json.load(f)
        print(f"Found {len(existing_results)} existing queries")
    
    # Determine how many to generate
    TARGET_TOTAL = 500
    BATCH_SIZE = 50
    start_idx = len(existing_results)
    
    if start_idx >= TARGET_TOTAL:
        print(f"Already have {start_idx} queries. Target is {TARGET_TOTAL}. Nothing to do!")
        return
    
    end_idx = min(start_idx + BATCH_SIZE, TARGET_TOTAL)
    num_to_generate = end_idx - start_idx
    
    print(f"\n{'='*60}")
    print(f"BASELINE GENERATION (NO METADATA):")
    print(f"  Already generated: {start_idx}")
    print(f"  This batch: {start_idx} → {end_idx} ({num_to_generate} queries)")
    print(f"  Target total: {TARGET_TOTAL}")
    print(f"  Remaining after this: {TARGET_TOTAL - end_idx}")
    print(f"{'='*60}\n")
    
    # Generate
    generator = SyntheticQueryGeneratorNoMetadata()
    batch_results = []
    
    print(f"Generating {num_to_generate} synthetic query-code pairs WITHOUT metadata...")
    print("(Using ONLY generic prompts - no metadata conditioning)")
    print(f"Estimated cost: ~${num_to_generate * 0.001:.2f} using gpt-4o-mini\n")
    
    for i in tqdm(range(num_to_generate)):
        result = generator.generate_query_and_code()
        
        if result:
            batch_results.append({
                'query': result['query'],
                'code': result['code']
            })
    
    # Combine with existing results
    all_results = existing_results + batch_results
    
    # Save
    with open(output_path, 'w') as f:
        json.dump(all_results, f, indent=2)
    
    print(f"\n✓ Generated {len(batch_results)} NEW synthetic query-code pairs (NO METADATA)")
    print(f"✓ Total now: {len(all_results)} / {TARGET_TOTAL}")
    print(f"✓ Saved to {output_path}")
    
    if len(all_results) < TARGET_TOTAL:
        remaining = TARGET_TOTAL - len(all_results)
        batches_remaining = (remaining + BATCH_SIZE - 1) // BATCH_SIZE
        print(f"\n⚠ Need {remaining} more queries ({batches_remaining} more batches of {BATCH_SIZE})")
        print(f"   Run this script {batches_remaining} more time(s) to reach {TARGET_TOTAL}")
    else:
        print(f"\n🎉 COMPLETE! Generated all {TARGET_TOTAL} baseline queries!")
    
    # Print examples
    if batch_results:
        print("\n=== EXAMPLES FROM THIS BATCH (NO METADATA) ===")
        for i in range(min(2, len(batch_results))):
            print(f"\n{'='*60}")
            print(f"Example {i+1}:")
            print(f"\nQuery:")
            print(f"  {batch_results[i]['query'][:150]}...")
            print(f"\nCode:")
            print(f"  {batch_results[i]['code'][:200]}...")

if __name__ == '__main__':
    main()

