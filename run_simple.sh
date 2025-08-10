#!/bin/bash

# Kill any existing instances
pkill -f temp_monitor

if ! command -v python3 &> /dev/null; then
    echo "Python3 is required but not installed"
    exit 1
fi

if ! python3 -c "import tempmonitor" 2>/dev/null; then
  echo "Installing package locally..."
  pip3 install -e .
fi
echo "Starting Temperature Monitor (simple)..."
python3 -m tempmonitor.cli simple