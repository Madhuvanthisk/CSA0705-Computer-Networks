
# TASK 5 - WI-FI 6 OR 5G FOR MOVING EQUIPMENT?

print("===== TASK 5: WIRELESS NETWORK ANALYSIS =====")

# 1. AGV HANDOVER CALCULATION

route_distance = 1200       # metres
agv_speed = 2               # metres per second

wifi_ap_spacing = 30        # metres
wifi_handover_time = 150    # milliseconds

fiveg_cell_coverage = 300   # metres
fiveg_handover_time = 20    # milliseconds

trip_time = route_distance / agv_speed

wifi_handovers = (route_distance // wifi_ap_spacing) - 1
fiveg_handovers = (route_distance // fiveg_cell_coverage) - 1

wifi_unreachable = wifi_handovers * wifi_handover_time
fiveg_unreachable = fiveg_handovers * fiveg_handover_time

print("\n===== AGV HANDOVER ANALYSIS =====")
print("Route Distance:", route_distance, "m")
print("AGV Speed:", agv_speed, "m/s")
print("Total Trip Time:", trip_time, "seconds")

print("\nWI-FI 6")
print("Number of Handovers:", wifi_handovers)
print("Total Unreachable Time:", wifi_unreachable, "ms")

print("\nPRIVATE 5G")
print("Number of Handovers:", fiveg_handovers)
print("Total Unreachable Time:", fiveg_unreachable, "ms")

# 2. 5G SERVICE TYPE SELECTION

print("\n===== 5G SERVICE TYPE MAPPING =====")
print("AGVs: URLLC - Low latency and high reliability")
print("Cameras: eMBB - High bandwidth video transmission")
print("Sensors: mMTC - Supports many connected devices")

# 3. SHORT-RANGE AND LOW-POWER TECHNOLOGIES

print("\n===== WIRELESS TECHNOLOGY SELECTION =====")
print("Bluetooth: Headsets and short-range device connections")
print("Zigbee: Low-power industrial sensor networks")
print("LoRa: Long-range, low-data-rate sensor communication")

# 4. FAST ROAMING ANALYSIS

print("\n===== WI-FI FAST ROAMING ANALYSIS =====")
print("IEEE 802.11r reduces Wi-Fi roaming delay.")
print("However, it does not guarantee a handover below 10 ms.")
print("Interference, congestion and retransmissions remain risks.")

# 5. LORAWAN CAPACITY CALCULATION

print("\n===== LORAWAN SENSOR CAPACITY =====")

number_of_sensors = 600
data_per_sensor = 50       # bytes per second
gateway_capacity = 5000    # bits per second

total_sensor_data = number_of_sensors * data_per_sensor
total_sensor_bps = total_sensor_data * 8

print("Number of Sensors:", number_of_sensors)
print("Data per Sensor:", data_per_sensor, "bytes/second")
print("Total Sensor Traffic:", total_sensor_bps, "bps")
print("LoRa Gateway Capacity:", gateway_capacity, "bps")

if total_sensor_bps <= gateway_capacity:
    print("Result: Traffic fits within gateway capacity.")
else:
    print("Result: Traffic exceeds gateway capacity.")

print("\nRECOMMENDATION")
print("Use LoRaWAN for suitable low-rate, non-critical sensors.")
print("Keep time-sensitive and high-rate sensors on Wi-Fi or wired networks.")
