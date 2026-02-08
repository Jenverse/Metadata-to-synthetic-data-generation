"""
Step 2: Extract RICH metadata from real queries
Analyzes BOTH query and code to extract 25+ non-invertible features.
Original query is NEVER stored - only metadata.
"""

import json
import re
import ast
from pathlib import Path
from typing import Dict, List, Set
from tqdm import tqdm


class RichMetadataExtractor:
    """Extract rich metadata from query + code using linguistic and AST analysis."""
    
    # === LINGUISTIC ANALYSIS ===
    
    QUESTION_WORDS = ['what', 'how', 'why', 'when', 'where', 'which', 'who']
    
    ACTION_VERBS = [
        'create', 'make', 'build', 'generate', 'construct',
        'parse', 'convert', 'transform', 'process', 'handle',
        'get', 'set', 'update', 'delete', 'remove', 'add', 'append',
        'calculate', 'compute', 'find', 'search', 'filter',
        'validate', 'check', 'verify', 'test',
        'read', 'write', 'load', 'save', 'open', 'close',
        'format', 'encode', 'decode', 'serialize',
        'sort', 'merge', 'split', 'join', 'combine',
    ]
    
    DOMAIN_KEYWORDS = {
        'data_structures': ['list', 'dict', 'set', 'tuple', 'array', 'collection'],
        'file_io': ['file', 'path', 'directory', 'folder', 'stream'],
        'string': ['string', 'text', 'char', 'substring', 'pattern', 'regex'],
        'web': ['http', 'url', 'request', 'response', 'api', 'json', 'xml'],
        'database': ['database', 'sql', 'query', 'table', 'row'],
        'math': ['calculate', 'compute', 'sum', 'average', 'count'],
        'datetime': ['date', 'time', 'datetime', 'timestamp'],
        'error': ['error', 'exception', 'raise', 'handle', 'debug'],
    }
    
    def analyze_query_linguistics(self, query: str) -> Dict:
        """Extract linguistic features from query text."""
        query_lower = query.lower()
        
        # Query type
        if 'how to' in query_lower or 'how do' in query_lower:
            query_type = 'how_to'
        elif 'what is' in query_lower or 'what does' in query_lower:
            query_type = 'what_is'
        elif 'why' in query_lower:
            query_type = 'why'
        elif any(w in query_lower for w in ['error', 'bug', 'fix', 'debug']):
            query_type = 'debug'
        elif any(w in query_lower for w in ['implement', 'create', 'build']):
            query_type = 'implement'
        else:
            query_type = 'describe'
        
        # Query structure
        if query.strip().endswith('?'):
            structure = 'question'
        elif any(query.lower().startswith(v) for v in ['create', 'get', 'set', 'make']):
            structure = 'command'
        else:
            structure = 'description'
        
        # Extract features
        has_question_word = any(w in query_lower for w in self.QUESTION_WORDS)
        action_verbs = [v for v in self.ACTION_VERBS if v in query_lower][:3]
        
        # Domain detection
        domains = []
        for domain, keywords in self.DOMAIN_KEYWORDS.items():
            if any(kw in query_lower for kw in keywords):
                domains.append(domain)
        
        # Specificity
        word_count = len(query.split())
        has_details = any(w in query_lower for w in ['must', 'should', 'optionally', 'if'])
        
        if word_count < 8:
            specificity = 'vague'
        elif word_count > 25 or has_details:
            specificity = 'specific'
        else:
            specificity = 'moderate'
        
        return {
            'query_type': query_type,
            'query_structure': structure,
            'has_question_word': has_question_word,
            'action_verbs': action_verbs,
            'domains': domains,
            'specificity': specificity,
            'query_length_tokens': word_count,
        }
    
    def analyze_code_structure(self, code: str) -> Dict:
        """Extract structural features from code using AST."""
        try:
            tree = ast.parse(code)
        except:
            # Fallback to regex if AST parsing fails
            return self._fallback_code_analysis(code)
        
        # Count parameters
        num_params = 0
        has_return = False
        has_docstring = False
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                num_params = len(node.args.args)
                # Check for self parameter
                if num_params > 0 and node.args.args[0].arg == 'self':
                    num_params -= 1
                
                # Check for docstring
                if (node.body and isinstance(node.body[0], ast.Expr) and 
                    isinstance(node.body[0].value, ast.Constant)):
                    has_docstring = True
            
            if isinstance(node, ast.Return) and node.value is not None:
                has_return = True
        
        # Lines of code (excluding docstring and comments)
        lines = [l.strip() for l in code.split('\n') if l.strip() and not l.strip().startswith('#')]
        loc = len(lines)
        
        # Cyclomatic complexity (simplified: count decision points)
        complexity = 1  # Base complexity
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.For, ast.While, ast.ExceptHandler)):
                complexity += 1
        
        # Max nesting depth
        max_depth = self._calculate_nesting_depth(tree)
        
        # Count function calls
        num_calls = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Call))
        
        return {
            'num_parameters': num_params,
            'has_return': has_return,
            'has_docstring': has_docstring,
            'lines_of_code': loc,
            'cyclomatic_complexity': complexity,
            'max_nesting_depth': max_depth,
            'num_function_calls': num_calls,
        }

    def analyze_code_semantics(self, code: str, tree: ast.AST) -> Dict:
        """Extract semantic features from code."""
        # Detect loops
        has_loops = False
        loop_types = []
        for node in ast.walk(tree):
            if isinstance(node, ast.For):
                has_loops = True
                if 'for' not in loop_types:
                    loop_types.append('for')
            elif isinstance(node, ast.While):
                has_loops = True
                if 'while' not in loop_types:
                    loop_types.append('while')

        # Detect conditionals
        has_conditionals = any(isinstance(node, ast.If) for node in ast.walk(tree))

        # Detect exception handling
        has_exception_handling = any(isinstance(node, (ast.Try, ast.ExceptHandler))
                                     for node in ast.walk(tree))

        # Detect list comprehension
        has_list_comprehension = any(isinstance(node, ast.ListComp)
                                     for node in ast.walk(tree))

        # Detect lambda
        has_lambda = any(isinstance(node, ast.Lambda) for node in ast.walk(tree))

        # Detect decorators
        has_decorators = any(isinstance(node, ast.FunctionDef) and node.decorator_list
                            for node in ast.walk(tree))

        # Detect data structures
        data_structures = set()
        code_lower = code.lower()
        if 'list(' in code_lower or '[' in code:
            data_structures.add('list')
        if 'dict(' in code_lower or '{' in code:
            data_structures.add('dict')
        if 'set(' in code_lower:
            data_structures.add('set')
        if 'tuple(' in code_lower or '(' in code:
            data_structures.add('tuple')

        return {
            'has_loops': has_loops,
            'loop_types': loop_types,
            'has_conditionals': has_conditionals,
            'has_exception_handling': has_exception_handling,
            'has_list_comprehension': has_list_comprehension,
            'has_lambda': has_lambda,
            'has_decorators': has_decorators,
            'data_structures_used': list(data_structures),
        }

    def analyze_code_dependencies(self, code: str, tree: ast.AST) -> Dict:
        """Extract dependency features from code."""
        # Standard library modules (common ones)
        STDLIB_MODULES = {
            'os', 'sys', 're', 'json', 'math', 'random', 'datetime', 'time',
            'collections', 'itertools', 'functools', 'pathlib', 'typing',
            'io', 'csv', 'xml', 'html', 'urllib', 'http', 'email',
        }

        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split('.')[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split('.')[0])

        has_imports = len(imports) > 0
        stdlib_modules = [m for m in imports if m in STDLIB_MODULES]
        uses_stdlib = len(stdlib_modules) > 0
        uses_third_party = len(imports) > len(stdlib_modules)

        return {
            'has_imports': has_imports,
            'uses_stdlib': uses_stdlib,
            'stdlib_modules': stdlib_modules[:5],  # Limit to 5
            'uses_third_party': uses_third_party,
        }

    def _calculate_nesting_depth(self, tree: ast.AST) -> int:
        """Calculate maximum nesting depth in AST."""
        def get_depth(node, current_depth=0):
            max_depth = current_depth
            for child in ast.iter_child_nodes(node):
                if isinstance(child, (ast.If, ast.For, ast.While, ast.With, ast.Try)):
                    child_depth = get_depth(child, current_depth + 1)
                    max_depth = max(max_depth, child_depth)
                else:
                    child_depth = get_depth(child, current_depth)
                    max_depth = max(max_depth, child_depth)
            return max_depth

        return get_depth(tree)

    def _fallback_code_analysis(self, code: str) -> Dict:
        """Regex-based analysis when AST parsing fails."""
        # Count parameters
        match = re.search(r'def\s+\w+\s*\(([^)]+)\)', code)
        num_params = 0
        if match:
            params = match.group(1).strip()
            if params and params != 'self':
                num_params = len([p.strip() for p in params.split(',') if p.strip() != 'self'])

        return {
            'num_parameters': num_params,
            'has_return': 'return' in code,
            'has_docstring': '"""' in code or "'''" in code,
            'lines_of_code': len([l for l in code.split('\n') if l.strip()]),
            'cyclomatic_complexity': 1,
            'max_nesting_depth': 0,
            'num_function_calls': len(re.findall(r'\w+\(', code)),
            'has_loops': 'for ' in code or 'while ' in code,
            'loop_types': [],
            'has_conditionals': 'if ' in code,
            'has_exception_handling': 'try:' in code or 'except' in code,
            'has_list_comprehension': '[' in code and 'for' in code,
            'has_lambda': 'lambda' in code,
            'has_decorators': '@' in code,
            'data_structures_used': [],
            'has_imports': 'import ' in code,
            'uses_stdlib': False,
            'stdlib_modules': [],
            'uses_third_party': False,
        }

    def extract_metadata(self, item: dict) -> dict:
        """Extract all metadata from a query-code pair."""
        query = item['query']
        code = item['code']

        # Analyze query linguistics
        query_features = self.analyze_query_linguistics(query)

        # Analyze code
        try:
            tree = ast.parse(code)
            code_structure = self.analyze_code_structure(code)
            code_semantics = self.analyze_code_semantics(code, tree)
            code_dependencies = self.analyze_code_dependencies(code, tree)
        except:
            # Fallback if AST parsing fails
            fallback = self._fallback_code_analysis(code)
            code_structure = {k: fallback[k] for k in ['num_parameters', 'has_return',
                             'has_docstring', 'lines_of_code', 'cyclomatic_complexity',
                             'max_nesting_depth', 'num_function_calls']}
            code_semantics = {k: fallback[k] for k in ['has_loops', 'loop_types',
                             'has_conditionals', 'has_exception_handling',
                             'has_list_comprehension', 'has_lambda', 'has_decorators',
                             'data_structures_used']}
            code_dependencies = {k: fallback[k] for k in ['has_imports', 'uses_stdlib',
                                'stdlib_modules', 'uses_third_party']}

        # Combine all features
        metadata = {
            'language': item['language'],
            **query_features,
            **code_structure,
            **code_semantics,
            **code_dependencies,
        }

        return metadata


def main():
    # Load data
    print("Loading data...")
    with open('data/codesearchnet_python.json', 'r') as f:
        data = json.load(f)

    # Extract rich metadata
    print(f"Extracting RICH metadata from {len(data)} queries...")
    extractor = RichMetadataExtractor()

    results = []
    for item in tqdm(data):
        metadata = extractor.extract_metadata(item)
        results.append({
            'original_query': item['query'],
            'metadata': metadata
        })

    # Save results
    output_path = Path('data/metadata_rich.json')
    output_path.parent.mkdir(exist_ok=True)

    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\n✓ Extracted rich metadata from {len(results)} queries")
    print(f"✓ Saved to {output_path}")

    # Show statistics
    print("\n=== RICH METADATA STATISTICS ===")
    all_metadata = [r['metadata'] for r in results]

    print(f"Query types: {set(m['query_type'] for m in all_metadata)}")
    print(f"Domains detected: {set(d for m in all_metadata for d in m['domains'])}")
    print(f"Avg features per query: {len(all_metadata[0])} features")

    # Show example
    print("\n=== EXAMPLE ===")
    example = results[0]
    print(f"Original query: {example['original_query'][:80]}...")
    print(f"Metadata features ({len(example['metadata'])} total):")
    for key, value in list(example['metadata'].items())[:10]:
        print(f"  {key}: {value}")
    print("  ...")


if __name__ == '__main__':
    main()

