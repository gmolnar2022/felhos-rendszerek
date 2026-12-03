#!/bin/bash
set -e
cd -- "$(dirname -- "$0")"
echo "============================="
echo "    BUSINESS SALES REPORT"
echo "============================="
echo "Date: $(date)"
echo "Server: $(hostname)"
echo "User: $(whoami)"
echo "-----------------------------"
echo "Total quantity:"
awk -F';' 'NR>1 {s+=$2} END {print s}' sales.csv
echo "Total revenue:"
awk -F';' 'NR>1 {s+=$3} END {print s " HUF"}' sales.csv
echo "-----------------------------"
echo "Report completed."
