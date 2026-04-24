#!/bin/bash

# SF-INT Project Run Script
# This script compiles the P4 program, starts Mininet, and loads the switches

set -e

echo "=== SF-INT Project Runner ==="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if P4C is installed
if ! command -v p4c &> /dev/null; then
    echo -e "${RED}Error: P4C compiler not found. Please install P4C.${NC}"
    exit 1
fi

# Check if BMv2 is installed
if ! command -v simple_switch &> /dev/null; then
    echo -e "${RED}Error: BMv2 simple_switch not found. Please install BMv2.${NC}"
    exit 1
fi

# Check if Mininet is installed
if ! python -c "import mininet" &> /dev/null; then
    echo -e "${RED}Error: Mininet not found. Please install Mininet.${NC}"
    exit 1
fi

echo -e "${YELLOW}Compiling P4 program...${NC}"
p4c --target bmv2 --arch v1model --std p4-16 p4src/sfint.p4 -o build/

if [ $? -eq 0 ]; then
    echo -e "${GREEN}P4 compilation successful!${NC}"
else
    echo -e "${RED}P4 compilation failed!${NC}"
    exit 1
fi

echo -e "${YELLOW}Starting Mininet topology...${NC}"

# Start Mininet with custom topology
sudo python topology/topo.py

echo -e "${GREEN}Mininet stopped. Cleaning up...${NC}"