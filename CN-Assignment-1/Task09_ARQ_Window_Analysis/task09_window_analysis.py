# TASK 9 - HOW BIG MUST THE WINDOW BE?

import math

print("===== TASK 9: ARQ WINDOW ANALYSIS =====")

# 1. HEAD OFFICE LINK CALCULATIONS
distance = 400000
speed = 2 * 10**8
bandwidth = 1 * 10**9
frame_size = 1500 * 8

transmission_time = frame_size / bandwidth
propagation_time = distance / speed
a = propagation_time / transmission_time

print("\n===== HEAD OFFICE LINK =====")
print("Transmission Time:", transmission_time, "seconds")
print("Propagation Time:", propagation_time, "seconds")
print("Bandwidth-Delay Ratio (a):", a)

# 2. STOP-AND-WAIT ARQ
stop_wait_utilisation = 1 / (1 + 2 * a)
stop_wait_throughput = bandwidth * stop_wait_utilisation

print("\n===== STOP-AND-WAIT ARQ =====")
print("Utilisation:", stop_wait_utilisation * 100, "%")
print("Throughput:", stop_wait_throughput, "bps")

# 3. MINIMUM WINDOW SIZE
window_size = math.ceil(1 + 2 * a)

gbn_bits = math.ceil(math.log2(window_size + 1))
sr_bits = math.ceil(math.log2(2 * window_size))

print("\n===== WINDOW SIZE AND SEQUENCE BITS =====")
print("Minimum Window Size:", window_size, "frames")
print("Go-Back-N Sequence Bits:", gbn_bits)
print("Selective Repeat Sequence Bits:", sr_bits)

# 4. SATELLITE LINK CALCULATIONS
satellite_distance = 36000 * 1000
satellite_bandwidth = 10 * 10**6
satellite_frame_size = 12000

satellite_transmission = satellite_frame_size / satellite_bandwidth
satellite_propagation = satellite_distance / speed
satellite_a = satellite_propagation / satellite_transmission

satellite_window = math.ceil(1 + 2 * satellite_a)

print("\n===== SATELLITE LINK =====")
print("Transmission Time:", satellite_transmission, "seconds")
print("Propagation Time:", satellite_propagation, "seconds")
print("Bandwidth-Delay Ratio (a):", satellite_a)
print("Minimum Window Size:", satellite_window, "frames")

# 5. SELECTIVE REPEAT WITH WINDOW SIZE 64
sr_window = 64

sr_utilisation = min(1, sr_window / (1 + 2 * a))
sr_throughput = bandwidth * sr_utilisation

receiver_buffer_frames = sr_window
receiver_buffer_bytes = receiver_buffer_frames * 1500

print("\n===== SELECTIVE REPEAT: WINDOW 64 =====")
print("Window Size:", sr_window, "frames")
print("Utilisation:", sr_utilisation * 100, "%")
print("Throughput:", sr_throughput, "bps")
print("Receiver Buffer:", receiver_buffer_frames, "frames")
print("Receiver Buffer:", receiver_buffer_bytes, "bytes")

