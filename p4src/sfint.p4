/* -*- P4_16 -*- */

/*
 * Simplified SF-INT Implementation
 * Core idea: Constant packet size using register + store-and-forward logic
 */

#include <core.p4>
#include <v1model.p4>

// Define constants
const bit<16> TYPE_IPV4 = 0x0800;
const bit<8>  TYPE_SFINT = 0x88;  // Custom protocol type for SF-INT

// Custom SF-INT header
header sf_int_t {
    bit<16> packet_id;
    bit<8>  node_id;
    bit<32> hop_latency;
}

// Standard headers
header ethernet_t {
    bit<48> dstAddr;
    bit<48> srcAddr;
    bit<16> etherType;
}

header ipv4_t {
    bit<4>    version;
    bit<4>    ihl;
    bit<8>    diffserv;
    bit<16>   totalLen;
    bit<16>   identification;
    bit<3>    flags;
    bit<13>   fragOffset;
    bit<8>    ttl;
    bit<8>    protocol;
    bit<16>   hdrChecksum;
    bit<32>   srcAddr;
    bit<32>   dstAddr;
}

// Metadata struct (if needed)
struct metadata {
    // Add any metadata fields if required
}

// Headers struct
struct headers {
    ethernet_t ethernet;
    ipv4_t     ipv4;
    sf_int_t   sf_int;
}

// Parser
parser MyParser(packet_in packet,
                out headers hdr,
                inout metadata meta,
                inout standard_metadata_t standard_metadata) {

    state start {
        transition parse_ethernet;
    }

    state parse_ethernet {
        packet.extract(hdr.ethernet);
        transition select(hdr.ethernet.etherType) {
            TYPE_IPV4: parse_ipv4;
            default: accept;
        }
    }

    state parse_ipv4 {
        packet.extract(hdr.ipv4);
        transition select(hdr.ipv4.protocol) {
            TYPE_SFINT: parse_sfint;
            default: accept;
        }
    }

    state parse_sfint {
        packet.extract(hdr.sf_int);
        transition accept;
    }
}

// Registers for storing telemetry
register<bit<32>>(1024) telemetry_reg;

// Ingress control
control MyIngress(inout headers hdr,
                  inout metadata meta,
                  inout standard_metadata_t standard_metadata) {

    // IPv4 forwarding table
    action drop() {
        mark_to_drop(standard_metadata);
    }

    action forward(bit<9> egress_port) {
        standard_metadata.egress_spec = egress_port;
    }

    table ipv4_lpm {
        key = {
            hdr.ipv4.dstAddr: lpm;
        }
        actions = {
            forward;
            drop;
        }
        size = 1024;
        default_action = drop();
    }

    apply {
        // Basic forwarding
        if (hdr.ipv4.isValid()) {
            ipv4_lpm.apply();
        }

        // SF-INT logic: Simplified store-and-forward
        if (hdr.sf_int.isValid()) {
            // Read incoming hop_latency
            bit<32> incoming_latency = hdr.sf_int.hop_latency;

            // Use packet_id as register index (simplified)
            bit<32> reg_index = (bit<32>)hdr.sf_int.packet_id % 1024;

            // Read stored value from register (previous hop's latency)
            bit<32> stored_latency;
            telemetry_reg.read(stored_latency, reg_index);

            // Store incoming value into register
            telemetry_reg.write(reg_index, incoming_latency);

            // Simulate current switch latency (use constant for simplicity)
            bit<32> current_latency = 100;  // Simulate 100us latency

            // Replace packet's hop_latency with current switch latency
            hdr.sf_int.hop_latency = current_latency;

            // Update node_id with switch ID (simulate switch 1,2,3)
            // For simplicity, use a constant; in real implementation, use metadata
            hdr.sf_int.node_id = 1;  // This would be set per switch
        }

        // If no SF-INT header, optionally add it (bonus)
        // For simplicity, assume packets already have it
    }
}

// Egress control (empty for this simplified version)
control MyEgress(inout headers hdr,
                 inout metadata meta,
                 inout standard_metadata_t standard_metadata) {
    apply { }
}

// Checksum computation
control MyComputeChecksum(inout headers hdr, inout metadata meta) {
    apply {
        update_checksum(
            hdr.ipv4.isValid(),
            { hdr.ipv4.version,
              hdr.ipv4.ihl,
              hdr.ipv4.diffserv,
              hdr.ipv4.totalLen,
              hdr.ipv4.identification,
              hdr.ipv4.flags,
              hdr.ipv4.fragOffset,
              hdr.ipv4.ttl,
              hdr.ipv4.protocol,
              hdr.ipv4.srcAddr,
              hdr.ipv4.dstAddr },
            hdr.ipv4.hdrChecksum,
            HashAlgorithm.csum16);
    }
}

// Deparser
control MyDeparser(packet_out packet, in headers hdr) {
    apply {
        packet.emit(hdr.ethernet);
        packet.emit(hdr.ipv4);
        packet.emit(hdr.sf_int);
    }
}

// Switch architecture
V1Switch(
    MyParser(),
    MyVerifyChecksum(),
    MyIngress(),
    MyEgress(),
    MyComputeChecksum(),
    MyDeparser()
) main;