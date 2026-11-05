
# TASK 3 - READ A CAPTURED FRAME LAYER BY LAYER

# Frame header sizes
ethernet_header = 14
ipv4_header = 20
tcp_header = 20
fcs = 4

# Robot command
robot_data = 12

robot_total = ethernet_header + ipv4_header + tcp_header + robot_data + fcs
robot_overhead = robot_total - robot_data
robot_percentage = (robot_overhead / robot_total) * 100

# Camera packet
camera_data = 1400

camera_total = ethernet_header + ipv4_header + tcp_header + camera_data + fcs
camera_overhead = camera_total - camera_data
camera_percentage = (camera_overhead / camera_total) * 100

# Router calculation
initial_ttl = 64
final_ttl = 61
routers = initial_ttl - final_ttl

# Alternative industrial protocol (without IP and TCP)
alternative_total = ethernet_header + robot_data + fcs
bytes_saved = robot_total - alternative_total

# Commands per second on a 100 Mbps link
link_speed = 100_000_000
commands_per_second = link_speed / (alternative_total * 8)

# Display results
print("===== ROBOT COMMAND ANALYSIS =====")
print("Application Data:", robot_data, "bytes")
print("Total Frame Size:", robot_total, "bytes")
print("Protocol Overhead:", robot_overhead, "bytes")
print("Overhead Percentage:", round(robot_percentage, 2), "%")

print("\n===== CAMERA PACKET ANALYSIS =====")
print("Application Data:", camera_data, "bytes")
print("Total Frame Size:", camera_total, "bytes")
print("Protocol Overhead:", camera_overhead, "bytes")
print("Overhead Percentage:", round(camera_percentage, 2), "%")

print("\n===== ROUTER ANALYSIS =====")
print("Initial TTL:", initial_ttl)
print("Final TTL:", final_ttl)
print("Routers Crossed:", routers)

print("\n===== ALTERNATIVE INDUSTRIAL PROTOCOL =====")
print("Alternative Frame Size:", alternative_total, "bytes")
print("Bytes Saved:", bytes_saved, "bytes")
print("Commands Per Second:", round(commands_per_second, 2))

print("\n===== OSI LAYER AND PDU ANALYSIS =====")
print("Ethernet II : Data Link Layer - Frame")
print("IPv4        : Network Layer - Packet")
print("TCP         : Transport Layer - Segment")
print("Modbus      : Application Layer - Data")

print("\n===== FAULT-TO-LAYER MAPPING =====")
print("Wrong MAC Address       : Data Link Layer")
print("TTL Reaches Zero        : Network Layer")
print("Destination Port Closed: Transport Layer")

print("\n===== TCP/IP MODEL MAPPING =====")
print("Application Layer : OSI Layers 5, 6, 7")
print("Transport Layer   : OSI Layer 4")
print("Internet Layer    : OSI Layer 3")
print("Network Access    : OSI Layers 1, 2")