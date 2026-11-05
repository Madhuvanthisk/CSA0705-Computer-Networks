
import math

print("===== TASK 4: CHOOSING A TRANSMISSION MEDIUM =====")

# 1. MEDIUM SELECTION
print("\n===== MEDIUM SELECTION =====")

runs = [
    ("Robot cell to welding area", "85 m",
     "Cat6A S/FTP", "Shielding protects against electromagnetic interference."),
    ("Office to shop-floor switch", "140 m",
     "Multimode Fibre", "Exceeds the 100 m copper Ethernet limit."),
    ("Shop floor to data centre", "550 m",
     "Single-Mode Fibre", "Suitable for longer distances with low signal loss."),
    ("Plant to head office", "400 km",
     "Leased Line", "Suitable for long-distance WAN connectivity.")
]

for name, distance, medium, reason in runs:
    print(f"\nRun: {name}")
    print(f"Distance: {distance}")
    print(f"Selected Medium: {medium}")
    print(f"Reason: {reason}")

# 2. ETHERNET DISTANCE LIMIT
print("\n===== ETHERNET DISTANCE LIMIT =====")
print("Maximum standard copper Ethernet channel: 100 metres")
print("Runs exceeding this limit:")
print("Office to shop-floor switch: 140 metres")
print("Shop floor to data centre: 550 metres")
print("Plant to head office: 400 kilometres")
print("These runs require a suitable non-copper-Ethernet solution.")

# 3. SHANNON CAPACITY CALCULATION
def shannon_capacity(bandwidth, snr_db):
    snr_linear = 10 ** (snr_db / 10)
    capacity = bandwidth * math.log2(1 + snr_linear)
    return snr_linear, capacity

print("\n===== SHANNON CAPACITY =====")

bandwidth = 250 * 10**6

for snr_db in [40, 15]:
    snr_linear, capacity = shannon_capacity(bandwidth, snr_db)
    print(f"\nBandwidth: 250 MHz")
    print(f"SNR: {snr_db} dB")
    print(f"Linear SNR: {snr_linear:.2f}")
    print(f"Shannon Capacity: {capacity / 10**9:.3f} Gbps")

# 4. TELEPHONE LINE SNR
print("\n===== TELEPHONE LINE SNR =====")

phone_bandwidth = 3100
required_rate = 56000

required_snr = 2 ** (required_rate / phone_bandwidth) - 1
required_snr_db = 10 * math.log10(required_snr)

print("Bandwidth: 3100 Hz")
print("Required Data Rate: 56 kbps")
print(f"Required Linear SNR: {required_snr:.2f}")
print(f"Required SNR: {required_snr_db:.2f} dB")
print("This is a very high SNR requirement for a telephone line.")

# 5. WI-FI 6 SHANNON CAPACITY
print("\n===== WI-FI 6 ANALYSIS =====")

wifi_bandwidth = 160 * 10**6
wifi_snr_db = 15

wifi_snr, wifi_capacity = shannon_capacity(
    wifi_bandwidth, wifi_snr_db
)

print("Channel Bandwidth: 160 MHz")
print("SNR: 15 dB")
print(f"Linear SNR: {wifi_snr:.2f}")
print(f"Shannon Capacity: {wifi_capacity / 10**6:.2f} Mbps")

print("\nWi-Fi 6 capacity is an ideal theoretical upper limit.")
print("Capacity alone cannot guarantee 10 ms command latency.")
print("Interference, contention, retransmissions and jitter must be considered.")
print("Shielded wired Ethernet is preferred for critical robot commands.")

# 6. PRACTICAL SPEED
print("\n===== PRACTICAL SPEED VS SHANNON LIMIT =====")
print("Actual link speed is lower due to:")
print("1. Protocol headers and transmission overhead.")
print("2. Noise and interference.")
print("3. Encoding and modulation limitations.")
print("4. Retransmissions and error correction.")
print("5. Hardware and implementation limitations.")
