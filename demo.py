#!/usr/bin/env python3

"""
SF-INT Logic Demonstration
Shows the core store-and-forward concept without requiring P4 hardware
"""

def simulate_sf_int_switch(packet_id, incoming_hop_latency, switch_id):
    """
    Simulate SF-INT logic at a single switch

    Args:
        packet_id: Unique packet identifier (used as register index)
        incoming_hop_latency: Latency value from previous hop
        switch_id: Current switch identifier

    Returns:
        new_hop_latency: Updated latency for this switch
    """

    # Simulate register storage (in real P4, this would be hardware registers)
    # Using a global dictionary to simulate register array
    global telemetry_register

    if packet_id not in telemetry_register:
        telemetry_register[packet_id] = 0

    # Step 1: Read incoming hop_latency from packet
    print(f"Switch {switch_id}: Received packet {packet_id} with hop_latency = {incoming_hop_latency}us")

    # Step 2: Read stored value from register (previous hop's latency)
    stored_latency = telemetry_register[packet_id]
    print(f"Switch {switch_id}: Stored latency from register = {stored_latency}us")

    # Step 3: Store incoming value into register
    telemetry_register[packet_id] = incoming_hop_latency
    print(f"Switch {switch_id}: Stored incoming latency ({incoming_hop_latency}us) in register")

    # Step 4: Replace packet's hop_latency with current switch latency
    # Simulate current switch processing latency
    current_switch_latency = 100 + (switch_id * 10)  # Different per switch
    new_hop_latency = current_switch_latency

    # Step 5: Update node_id
    new_node_id = switch_id

    print(f"Switch {switch_id}: Updated packet hop_latency to {new_hop_latency}us")
    print(f"Switch {switch_id}: Updated node_id to {new_node_id}")
    print(f"Switch {switch_id}: Packet size remains constant (always 1 telemetry record)")
    print("-" * 60)

    return new_hop_latency, new_node_id

def demonstrate_sf_int():
    """Demonstrate SF-INT across multiple switches"""

    print("=== SF-INT Store-and-Forward Logic Demonstration ===\n")
    print("Core Concept: Constant packet size using register-based telemetry storage")
    print("Traditional INT: Packet grows with each hop")
    print("SF-INT: Packet size stays constant, telemetry stored in switch registers\n")

    # Initialize global register (simulates hardware registers)
    global telemetry_register
    telemetry_register = {}

    # Simulate packet flow: h1 -> s1 -> s2 -> s3 -> h2
    packet_id = 12345  # Unique packet identifier
    initial_hop_latency = 0  # Starting value

    print(f"Initial packet {packet_id}: hop_latency = {initial_hop_latency}us")
    print("Starting journey: h1 -> s1 -> s2 -> s3 -> h2\n")

    # Switch 1
    latency_s1, node_s1 = simulate_sf_int_switch(packet_id, initial_hop_latency, 1)

    # Switch 2
    latency_s2, node_s2 = simulate_sf_int_switch(packet_id, latency_s1, 2)

    # Switch 3
    latency_s3, node_s3 = simulate_sf_int_switch(packet_id, latency_s2, 3)

    print("Final packet at h2:")
    print(f"  Packet ID: {packet_id}")
    print(f"  Final hop_latency: {latency_s3}us (from switch {node_s3})")
    print("  Packet size: CONSTANT throughout journey")
    print("  Telemetry history stored in switch registers:")
    print(f"    s1 register[{packet_id}] = {telemetry_register.get(packet_id, 0)}us")
    print(f"    s2 register[{packet_id}] = {telemetry_register.get(packet_id, 0)}us")
    print(f"    s3 register[{packet_id}] = {telemetry_register.get(packet_id, 0)}us")
    print("\n=== Key Benefits ===")
    print("Constant packet size (no growth)")
    print("Single telemetry record per packet")
    print("Previous telemetry preserved in registers")
    print("Scalable for many hops")
    print("Hardware-efficient implementation")

if __name__ == "__main__":
    demonstrate_sf_int()