#!/bin/bash

# Complete pipeline for core validation experiment
# Run all 4 steps sequentially

echo "=========================================="
echo "Core Validation: Metadata → Synthetic Queries"
echo "=========================================="
echo ""

# Check for .env file
if [ ! -f .env ]; then
    echo "⚠ WARNING: .env file not found"
    echo "Please copy .env.example to .env and add your OpenAI API key"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "Step 1/4: Loading CodeSearchNet data..."
python 1_load_codesearchnet.py
if [ $? -ne 0 ]; then
    echo "❌ Step 1 failed"
    exit 1
fi
echo ""

echo "Step 2/4: Extracting metadata..."
python 2_extract_metadata.py
if [ $? -ne 0 ]; then
    echo "❌ Step 2 failed"
    exit 1
fi
echo ""

echo "Step 3/4: Generating synthetic queries..."
python 3_generate_synthetic.py
if [ $? -ne 0 ]; then
    echo "❌ Step 3 failed"
    exit 1
fi
echo ""

echo "Step 4/4: Evaluating results..."
python 4_evaluate.py
if [ $? -ne 0 ]; then
    echo "❌ Step 4 failed"
    exit 1
fi
echo ""

echo "=========================================="
echo "✓ All steps completed successfully!"
echo "=========================================="
echo ""
echo "Results saved to:"
echo "  - data/evaluation_results.json"
echo "  - results/length_distribution.png"
echo ""

