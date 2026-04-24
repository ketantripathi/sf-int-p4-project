#!/usr/bin/env python

"""
Mininet topology for SF-INT demonstration
Linear topology: h1 -- s1 -- s2 -- s3 -- h2
"""

from mininet.net import Mininet
from mininet.node import Controller, RemoteController
from mininet.cli import CLI
from mininet.log import setLogLevel, info
from mininet.link import Link, TCLink

def create_topology():
    """Create the network topology"""

    # Create Mininet instance
    net = Mininet(controller=Controller, link=TCLink)

    # Add controller
    info('*** Adding controller\n')
    net.addController('c0')

    # Add hosts
    info('*** Adding hosts\n')
    h1 = net.addHost('h1', ip='10.0.0.1/24')
    h2 = net.addHost('h2', ip='10.0.0.2/24')

    # Add switches
    info('*** Adding switches\n')
    s1 = net.addSwitch('s1')
    s2 = net.addSwitch('s2')
    s3 = net.addSwitch('s3')

    # Create links
    info('*** Creating links\n')
    net.addLink(h1, s1)
    net.addLink(s1, s2)
    net.addLink(s2, s3)
    net.addLink(s3, h2)

    # Start network
    info('*** Starting network\n')
    net.start()

    # Configure interfaces
    info('*** Configuring interfaces\n')
    h1.cmd('ifconfig h1-eth0 10.0.0.1/24')
    h2.cmd('ifconfig h2-eth0 10.0.0.2/24')

    # Set default routes
    h1.cmd('route add default gw 10.0.0.2 dev h1-eth0')  # Route to h2 via s1
    h2.cmd('route add default gw 10.0.0.1 dev h2-eth0')  # Route to h1 via s3

    return net

if __name__ == '__main__':
    setLogLevel('info')
    net = create_topology()

    # Open CLI
    info('*** Running CLI\n')
    CLI(net)

    # Clean up
    info('*** Stopping network\n')
    net.stop()