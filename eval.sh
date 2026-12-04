#!/bin/bash

echo "Starting evaluation..."
echo "----------------------"

# Array of problem names and their corresponding python files
declare -a problems=(
    "Water Jugs:water_jugs.py"
    "Word Ladder:word_ladder.py"
    "Kingdoms:kingdoms.py"
    "Frequent Miles:frequent_miles.py"
)

# Colors for output
GREEN=' [0;32m'
RED=' [0;31m'
NC=' [0m' # No Color

for problem in "${problems[@]}"; do
    IFS=":" read -r name py_file <<< "$problem"
    
    echo "Evaluating $name ($py_file):"
    
    # Check if the python file exists
    if [ ! -f "$py_file" ]; then
        echo -e "  ${RED}[MISSING]${NC} Source file $py_file not found."
        echo ""
        continue
    fi
    
    # Extract the base name for input/output files (e.g., water_jugs)
    base_name="${py_file%.py}"
    
    # Find all input files for this problem
    in_files=$(ls ${base_name}.in* 2>/dev/null)
    
    if [ -z "$in_files" ]; then
        echo "  No input files found (${base_name}.in*)."
        echo ""
        continue
    fi
    
    for in_file in $in_files; do
        # Determine corresponding output file
        suffix="${in_file##*.in}"
        out_file="${base_name}.out${suffix}"
        
        # Check if the expected output file exists
        if [ ! -f "$out_file" ]; then
            echo -e "  ${RED}[WARNING]${NC} Test case $suffix: Expected output file $out_file not found."
            continue
        fi
        
        # Run the python script with the input file and save output to a temporary file
        temp_out=$(mktemp)
        python3 "$py_file" < "$in_file" > "$temp_out"
        
        # Compare the output with the expected output using diff
        if diff -q "$temp_out" "$out_file" > /dev/null; then
            echo -e "  ${GREEN}[PASS]${NC} Test case $suffix"
        else
            echo -e "  ${RED}[FAIL]${NC} Test case $suffix"
            echo "    Differences:"
            diff "$temp_out" "$out_file" | sed 's/^/    /'
        fi
        
        # Clean up temporary file
        rm "$temp_out"
    done
    echo ""
done

echo "Evaluation complete."