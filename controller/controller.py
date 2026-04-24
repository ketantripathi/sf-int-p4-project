#!/usr/bin/env python

"""
Simple SF-INT Controller
This controller installs forwarding rules on BMv2 switches
"""

import sys
import os
from p4utils.utils.helper import load_topo
from p4utils.utils.sswitch_API import SimpleSwitchAPI

class SFINTController:

    def __init__(self, sw_name):
        self.sw_name = sw_name
        self.topo = load_topo('topology/topo.py')  # Assuming topo file
        self.controller = SimpleSwitchAPI(self.sw_name)

    def install_rules(self):
        """Install IPv4 forwarding rules"""

        # Example rules - adjust based on topology
        if self.sw_name == 's1':
            self.controller.table_add('ipv4_lpm', 'forward', ['10.0.0.2/32'], ['1'])
            self.controller.table_add('ipv4_lpm', 'forward', ['10.0.0.1/32'], ['0'])

        elif self.sw_name == 's2':
            self.controller.table_add('ipv4_lpm', 'forward', ['10.0.0.2/32'], ['1'])
            self.controller.table_add('ipv4_lpm', 'forward', ['10.0.0.1/32'], ['0'])

        elif self.sw_name == 's3':
            self.controller.table_add('ipv4_lpm', 'forward', ['10.0.0.1/32'], ['1'])
            self.controller.table_add('ipv4_lpm', 'forward', ['10.0.0.2/32'], ['0'])

        print(f"Rules installed on {self.sw_name}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python controller.py <switch_name>")
        sys.exit(1)

    sw_name = sys.argv[1]
    controller = SFINTController(sw_name)
    controller.install_rules()