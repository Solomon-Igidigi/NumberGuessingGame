import ipaddress

def subnet_calculator():
    print("=== Subnetting Calculator ===")

    cidr_input = input("Enter IP address in CIDR notation: ")

    try:
        network = ipaddress.ip_network(cidr_input, strict=False)
    except ValueError as e:
        print(f"Invalid input: {e}")
        return

    print("\n--- Subnet Info ---\n")
    print(f"Network Address: {network.network_address}")
    print(f"Broadcast Address: {network.broadcast_address}")
    print(f"subnet mask: {network.netmask}")
    print(f"wildcard mask: {network.hostmask}")
    print(f"Total Hosts: {network.num_addresses}")


    if network.num_addresses > 2:
        all_hosts = list(network.hosts())
        print(f"Usable Hosts:         {network.num_addresses - 2}")
        print(f"First Usable Host:    {all_hosts[0]}")
        print(f"Last Usable Host:     {all_hosts[-1]}")

    else:
        print("Usable Hosts:         0 (Subnet too small)")

    print(f"Prefix Length:        /{network.prefixlen}")
    print("-------------------------------")


subnet_calculator()

