# SF-INT: Simplified In-band Network Telemetry Implementation

## Overview

This project implements a simplified version of the research paper "An Integrated Solution for High-efficiency In-band Network Telemetry (SF-INT)". The core idea demonstrated is **constant packet size** using register-based store-and-forward logic.

## What is SF-INT?

SF-INT (Store-and-Forward In-band Network Telemetry) is a technique that maintains constant packet size during telemetry collection, unlike traditional INT which causes packets to grow with each hop.

### Key Innovation
- **Traditional INT**: Each switch appends telemetry data, causing packet size to increase
- **SF-INT**: Switches store previous telemetry in registers and replace packet data, keeping size constant

## Implementation

### Core Components

1. **P4 Program** (`p4src/sfint.p4`)
   - Custom SF-INT header with packet_id, node_id, hop_latency
   - Register array to store previous hop telemetry
   - Store-and-forward logic in ingress pipeline

2. **Mininet Topology** (`topology/topo.py`)
   - Linear topology: h1 -- s1 -- s2 -- s3 -- h2
   - 3 BMv2 switches, 2 hosts

3. **Control Plane** (`controller/controller.py` or `scripts/commands.txt`)
   - IPv4 forwarding rules
   - Routes packets from h1 to h2 through all switches

### SF-INT Logic (Simplified)

At each switch:
1. Read incoming `hop_latency` from packet
2. Read stored value from register (using packet_id as index)
3. Store incoming value into register
4. Replace packet's `hop_latency` with current switch latency
5. Update `node_id` with switch ID

**Result**: Packet always carries exactly ONE telemetry record, size remains constant.

## What Was Implemented vs Original Paper

### Implemented (Simplified)
- ✅ Register-based telemetry storage
- ✅ Store-and-forward header updates
- ✅ Constant packet size
- ✅ Basic IPv4 forwarding
- ✅ Mininet demonstration

### Not Implemented (Complex features from paper)
- ❌ SmartNIC integration
- ❌ Complex rule tables
- ❌ Advanced telemetry aggregation
- ❌ Full INT feature set

## How to Run

### Prerequisites
- P4C compiler
- BMv2 (Behavioral Model)
- Mininet
- Python 3

### Steps

1. **Compile P4 Program**
   ```bash
   cd /path/to/project
   p4c --target bmv2 --arch v1model --std p4-16 p4src/sfint.p4 -o build/
   ```

2. **Run the Project**
   ```bash
   ./scripts/run.sh
   ```
   This will:
   - Compile the P4 program
   - Start Mininet topology
   - Load BMv2 switches
   - Open Mininet CLI

3. **Configure Switches** (in separate terminals)
   ```bash
   # Terminal 1: Switch s1
   python controller/controller.py s1

   # Terminal 2: Switch s2
   python controller/controller.py s2

   # Terminal 3: Switch s3
   python controller/controller.py s3
   ```

4. **Test the System** (from Mininet CLI)
   ```bash
   mininet> h1 ping h2
   ```

## Demonstration

### Expected Behavior
- Packets flow: h1 → s1 → s2 → s3 → h2
- At each switch, SF-INT logic executes
- Packet size remains constant throughout
- `hop_latency` field updates per switch
- Only ONE telemetry record per packet

### Verification Commands
```bash
# From Mininet CLI
mininet> h1 tcpdump -i h1-eth0 -w capture.pcap &
mininet> h1 ping -c 3 h2
mininet> h1 kill %1

# Analyze capture
tcpdump -r capture.pcap -vv
```

Look for:
- Constant packet size
- SF-INT header present
- Changing hop_latency values
- Single telemetry record per packet

## Files Structure

```
project/
├── p4src/sfint.p4          # P4 program
├── topology/topo.py        # Mininet topology
├── scripts/
│   ├── run.sh             # Run script
│   └── commands.txt       # CLI commands
├── controller/controller.py # Python controller
└── README.md              # This file
```

## Debugging

- Check P4 compilation errors
- Verify switch logs in Mininet
- Use `tcpdump` to inspect packets
- Add `log_msg` statements in P4 for debugging

## Future Enhancements

- Add real latency measurement
- Implement per-switch node_id assignment
- Add telemetry collection at receiver
- Compare with standard INT implementation

## References

- Original Paper: "An Integrated Solution for High-efficiency In-band Network Telemetry (SF-INT)"
- P4 Language: https://p4.org/
- BMv2: https://github.com/p4lang/behavioral-model
- Mininet: http://mininet.org/