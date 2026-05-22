#!/bin/bash

status=true

# Execute the sorting demo
result=$(uv run python -O ./sorting_demo.py 2>&1)
err=$?

# Check if the script exited successfully
if [[ $err == "0" ]]; then
  echo "Demo script executed without errors"
else
  echo "Demo script exited with error code $err" >&2
  status=false
fi

# Verify that all three algorithms produced output

if echo "$result" | grep -q "Builtin sort (Timsort)"; then
  echo "Builtin sort integration passed"
else
  echo "Builtin sort integration failed" >&2
  status=false
fi

if echo "$result" | grep -q "Bubble sort O(N^2)"; then
  echo "Bubble sort integration passed"
else
  echo "Bubble sort integration failed" >&2
  status=false
fi

if echo "$result" | grep -q "Quicksort O(N log N)"; then
  echo "Quicksort integration passed"
else
  echo "Quicksort integration failed" >&2
  status=false
fi

# Verify that performance metrics are present

if echo "$result" | grep -q "Comparisons:" && echo "$result" | grep -q "Estimated Swaps:"; then
  echo "Performance metrics are present"
else
  echo "Performance metrics are missing" >&2
  status=false
fi


 $status