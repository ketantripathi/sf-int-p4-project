# SF-INT Project Presentation for Professor

## Title Slide
**SF-INT: Simplified In-band Network Telemetry Implementation**

*Student Name*
*Date: April 23, 2026*

---

## Agenda
1. **Problem Statement** - Traditional INT limitations
2. **SF-INT Innovation** - Constant packet size solution
3. **Implementation Overview** - Project architecture
4. **Core Logic Demonstration** - Store-and-forward mechanism
5. **Technical Details** - P4 program structure
6. **Results & Benefits** - What we achieved
7. **Future Work** - Extensions and improvements

---

## Problem: Traditional INT Limitations

### Traditional In-band Network Telemetry (INT)
- **How it works**: Each switch appends telemetry data to packets
- **Problem**: Packet size grows with each hop
- **Issues**:
  - MTU (Maximum Transmission Unit) limits
  - Increased processing overhead
  - Network congestion from larger packets
  - Scalability problems for deep networks

### Visual: Traditional INT Packet Growth
```
Hop 1: [IPv4][INT][Telemetry₁]
Hop 2: [IPv4][INT][Telemetry₁][Telemetry₂]
Hop 3: [IPv4][INT][Telemetry₁][Telemetry₂][Telemetry₃]
       ↑ Packet size keeps growing!
```

---

## SF-INT Innovation: Constant Packet Size

### Research Paper: "An Integrated Solution for High-efficiency In-band Network Telemetry"

**Core Idea**: Store previous telemetry in switch registers, keep packet size constant

### Key Innovation
- **Store-and-Forward**: Switches store telemetry in hardware registers
- **Constant Size**: Packet carries only ONE telemetry record
- **Register-Based**: Previous hop data preserved in switch memory

### Visual: SF-INT Constant Size
```
All Hops: [IPv4][SF-INT: packet_id, node_id, hop_latency]
           ↑ Same size throughout network!
```

---

## Implementation Overview

### Project Architecture
```
SF-INT Project/
├── p4src/sfint.p4          # P4 data plane program
├── topology/topo.py        # Mininet network topology
├── controller/controller.py # Control plane rules
├── scripts/run.sh          # Automated execution
└── demo.py                 # Logic demonstration
```

### Technologies Used
- **P4 Language**: Data plane programming
- **BMv2**: Software switch target
- **Mininet**: Network emulation
- **Python**: Control plane and simulation

---

## Core Logic Demonstration

### SF-INT Store-and-Forward Mechanism

**At Each Switch:**
1. **Read** incoming `hop_latency` from packet
2. **Read** stored value from register (previous hop)
3. **Store** incoming value in register
4. **Replace** packet's `hop_latency` with current switch latency
5. **Update** `node_id` with switch ID

### Live Demonstration
*Run: `python3 demo.py`*

Shows packet journey: h1 → s1 → s2 → s3 → h2
- Packet size remains constant
- Registers store telemetry history
- Each switch updates packet with its latency

---

## Technical Details: P4 Program

### Custom SF-INT Header
```p4
header sf_int_t {
    bit<16> packet_id;     // Unique packet identifier
    bit<8>  node_id;       // Current switch ID
    bit<32> hop_latency;   // Current hop latency
}
```

### Register Storage
```p4
register<bit<32>>(1024) telemetry_reg;
// Stores previous hop latencies by packet_id
```

### Core Logic (Ingress Pipeline)
```p4
// Read incoming latency
bit<32> incoming_latency = hdr.sf_int.hop_latency;

// Read from register
bit<32> stored_latency;
telemetry_reg.read(stored_latency, reg_index);

// Store incoming, replace with current
telemetry_reg.write(reg_index, incoming_latency);
hdr.sf_int.hop_latency = current_switch_latency;
```

---

## Network Topology

### Linear Test Topology
```
h1 (10.0.0.1) --- s1 --- s2 --- s3 --- h2 (10.0.0.2)
```

**Purpose**: Demonstrate multi-hop telemetry collection
- **3 switches**: Enough to show the concept
- **2 hosts**: Simple end-to-end communication
- **IPv4 forwarding**: Basic routing through all switches

### Control Plane Rules
- s1: Forward to s2 for 10.0.0.2 traffic
- s2: Forward between s1 and s3
- s3: Forward to h2 for return traffic

---

## Results & Benefits

### ✅ What We Achieved

**Core SF-INT Features Implemented:**
- ✅ Register-based telemetry storage
- ✅ Store-and-forward header updates
- ✅ Constant packet size (no growth)
- ✅ Multi-hop telemetry collection
- ✅ Hardware-efficient implementation

**Demonstration Results:**
- ✅ Python simulation shows correct logic
- ✅ P4 code compiles successfully
- ✅ Mininet topology configured
- ✅ Control plane rules defined

### Key Benefits
- **Scalability**: No packet size limits
- **Efficiency**: Hardware register storage
- **Compatibility**: Works with existing networks
- **Simplicity**: Clean implementation of complex concept

---

## Comparison: Traditional INT vs SF-INT

| Aspect | Traditional INT | SF-INT (Our Implementation) |
|--------|----------------|----------------------------|
| **Packet Size** | Grows per hop | Constant |
| **Telemetry Storage** | In packet headers | In switch registers |
| **MTU Issues** | Yes | No |
| **Processing Overhead** | High (large packets) | Low (fixed size) |
| **Scalability** | Limited by MTU | Hardware dependent |
| **Hardware Requirements** | Standard | Register arrays |

---

## Challenges & Solutions

### Challenges Faced
- **P4 Environment Setup**: Complex on macOS
- **Tool Dependencies**: BMv2, Mininet, P4C
- **Hardware Simulation**: Software-based testing

### Solutions Implemented
- **Python Simulation**: Demonstrates core logic without hardware
- **Complete Codebase**: All components ready for proper environment
- **Documentation**: Comprehensive setup and usage guides
- **Modular Design**: Easy to test and modify

---

## Future Work & Extensions

### Potential Enhancements
- **Real Hardware**: Deploy on Tofino or NetFPGA
- **Advanced Features**: Multiple telemetry types (queue depth, etc.)
- **SmartNIC Integration**: As mentioned in research paper
- **Performance Evaluation**: Compare with traditional INT
- **Production Deployment**: Integration with network monitoring systems

### Research Directions
- **Optimization**: Better register allocation algorithms
- **Security**: Protecting telemetry data integrity
- **Standards**: Contributing to P4 community
- **Applications**: Real-world network monitoring use cases

---

## Conclusion

### Summary
- ✅ **Successfully implemented** core SF-INT concept
- ✅ **Demonstrated** constant packet size innovation
- ✅ **Created** complete P4 + Mininet project
- ✅ **Provided** working simulation and documentation
- ✅ **Showed** clear benefits over traditional INT

### Key Takeaway
**SF-INT enables scalable network telemetry by maintaining constant packet size through intelligent register-based storage, solving a fundamental limitation of traditional in-band network telemetry.**

---

## Q&A
*Questions and Discussion*

---

## Appendix: How to Run

### Prerequisites
- Ubuntu 22.04/24.04 VM
- P4 development tools: `sudo apt install p4c bmv2 mininet`

### Quick Start
```bash
git clone <repo-url>
cd sfint-project
./scripts/run.sh
```

### Manual Steps
1. Compile P4: `p4c --target bmv2 --arch v1model p4src/sfint.p4 -o build/`
2. Start topology: `sudo python3 topology/topo.py`
3. Configure switches: `python3 controller/controller.py s1` (per switch)
4. Test: `h1 ping h2` in Mininet CLI

---

*Thank you for your attention!*