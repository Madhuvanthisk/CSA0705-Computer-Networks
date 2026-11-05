
# TASK 1: SMART MANUFACTURING PLANT TRAFFIC SIZING

# Robot Controllers
robots = 40
command_size = 200
command_interval = 0.002

robot_traffic = (robots * command_size * 8) / command_interval
robot_traffic = robot_traffic / 1000000

# Vibration Sensors
sensors = 600
sensor_data = 50

sensor_traffic = (sensors * sensor_data * 8) / 1000000

# CCTV Cameras
cameras = 24
camera_rate = 4

cctv_traffic = cameras * camera_rate

# Office Users
office_users = 150
active_percentage = 0.10
user_rate = 2

active_users = office_users * active_percentage
office_traffic = active_users * user_rate

# Total Traffic Per Production Line
line_total = (
    robot_traffic +
    sensor_traffic +
    cctv_traffic +
    office_traffic
)

# Total Traffic for 8 Production Lines
plant_total = line_total * 8

# Alternative: Motion-Triggered CCTV (5%)
new_cctv = cctv_traffic * 0.05

new_line_total = (
    robot_traffic +
    sensor_traffic +
    new_cctv +
    office_traffic
)

new_plant_total = new_line_total * 8

# Uplink Utilisation
uplink_capacity = 1000

original_utilisation = (plant_total / uplink_capacity) * 100
new_utilisation = (new_plant_total / uplink_capacity) * 100

# Display Results
print("SMART MANUFACTURING PLANT - TASK 1")
print("-----------------------------------")

print("\nTRAFFIC CALCULATION")
print(f"Robot Traffic       : {robot_traffic:.2f} Mbps")
print(f"Sensor Traffic      : {sensor_traffic:.2f} Mbps")
print(f"CCTV Traffic        : {cctv_traffic:.2f} Mbps")
print(f"Office Traffic      : {office_traffic:.2f} Mbps")

print("\nORIGINAL NETWORK")
print(f"Total Line Traffic  : {line_total:.2f} Mbps")
print(f"Total Plant Traffic : {plant_total:.2f} Mbps")
print(f"Uplink Utilisation  : {original_utilisation:.3f}%")

print("\nALTERNATIVE NETWORK")
print(f"New CCTV Traffic    : {new_cctv:.2f} Mbps")
print(f"New Line Traffic    : {new_line_total:.2f} Mbps")
print(f"New Plant Traffic   : {new_plant_total:.2f} Mbps")
print(f"New Uplink Usage    : {new_utilisation:.3f}%")

print("\nFINAL EVALUATION")

if plant_total > uplink_capacity:
    print("Original 1 Gbps Uplink: INSUFFICIENT")
else:
    print("Original 1 Gbps Uplink: SUFFICIENT")

if new_plant_total > uplink_capacity:
    print("Alternative 1 Gbps Uplink: INSUFFICIENT")
else:
    print("Alternative 1 Gbps Uplink: SUFFICIENT")

# Delay Versus Volume Comparison

print("\nDELAY VS VOLUME COMPARISON")
print("-----------------------------------")

print("1. Robot Controllers")
print("   Volume: 32 Mbps")
print("   Delay Impact: CRITICAL")
print("   Reason: 100 ms exceeds the 10 ms deadline.")

print("\n2. Vibration Sensors")
print("   Volume: 0.24 Mbps")
print("   Delay Impact: HIGH")
print("   Reason: Delayed readings can postpone fault detection.")

print("\n3. CCTV Cameras")
print("   Volume: 96 Mbps")
print("   Delay Impact: MODERATE")
print("   Reason: Delayed video affects real-time monitoring.")

print("\n4. Office Users")
print("   Volume: 30 Mbps")
print("   Delay Impact: LOW")
print("   Reason: Office applications can tolerate short delays.")


# Queueing Analysis

print("\nQUEUEING ANALYSIS")
print("-----------------------------------")

print("Robot Traffic       : 32 Mbps")
print("CCTV Traffic        : 96 Mbps")
print("Combined Traffic    : 128 Mbps")

print("\nIf both share the same FIFO queue:")
print("1. CCTV packets can occupy the queue.")
print("2. Robot commands may wait behind CCTV packets.")
print("3. Queueing delay and jitter can increase.")
print("4. Robot commands may miss their 10 ms deadline.")

print("\nRECOMMENDATION")
print("Use QoS priority scheduling for robot traffic.")
print("Use traffic shaping for CCTV traffic.")
