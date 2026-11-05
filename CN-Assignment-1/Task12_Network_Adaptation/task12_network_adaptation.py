
# TASK 12 - NETWORK ADAPTATION ANALYSIS
# Computer Networks Assignment 1

from pathlib import Path

RESULTS_DIR = Path(__file__).parent / "Results"
RESULTS_DIR.mkdir(exist_ok=True)

results = []


def show(value=""):
    print(value)
    results.append(str(value))


show("=" * 60)
show("TASK 12 - NETWORK ADAPTATION ANALYSIS")
show("=" * 60)


# ----------------------------------------------------------
# A. IMPACT ANALYSIS - AGV TRAFFIC
# ----------------------------------------------------------

show("\nA. AGV TRAFFIC CALCULATION")
show("-" * 60)

# Original traffic from Task 1
original_plant_traffic = 1265.92
motion_triggered_traffic = 536.32

# Explicit assumption:
# Each AGV uses the same command profile as one robot controller
# in Task 1: 200 bytes every 2 milliseconds.

number_of_agvs = 50
command_size_bytes = 200
command_interval_ms = 2

commands_per_second = 1000 / command_interval_ms

agv_traffic_per_device = (
    command_size_bytes * commands_per_second * 8
) / 1_000_000

additional_agv_traffic = (
    number_of_agvs * agv_traffic_per_device
)

revised_continuous_traffic = (
    original_plant_traffic + additional_agv_traffic
)

revised_motion_traffic = (
    motion_triggered_traffic + additional_agv_traffic
)

# Link utilisation
original_1gbps_utilisation = (
    original_plant_traffic / 1000
) * 100

revised_1gbps_utilisation = (
    revised_continuous_traffic / 1000
) * 100

revised_10gbps_utilisation = (
    revised_continuous_traffic / 10000
) * 100

show(f"Original Plant Traffic: {original_plant_traffic:.2f} Mbps")
show(f"AGV Count: {number_of_agvs}")
show(f"Command Size: {command_size_bytes} bytes")
show(f"Command Interval: {command_interval_ms} ms")
show(f"Commands per Second per AGV: {commands_per_second:.0f}")
show(f"Traffic per AGV: {agv_traffic_per_device:.2f} Mbps")
show(f"Additional AGV Traffic: {additional_agv_traffic:.2f} Mbps")

show(f"Revised Continuous Traffic: {revised_continuous_traffic:.2f} Mbps")
show(f"Revised Motion-Triggered Traffic: {revised_motion_traffic:.2f} Mbps")

show(f"Original 1 Gbps Utilisation: {original_1gbps_utilisation:.2f}%")
show(f"Revised 1 Gbps Utilisation: {revised_1gbps_utilisation:.2f}%")
show(f"Revised 10 Gbps Utilisation: {revised_10gbps_utilisation:.2f}%")


# ----------------------------------------------------------
# B. TEST ORIGINAL DESIGN - HANDOVER CALCULATIONS
# ----------------------------------------------------------

show("\n\nB. HANDOVER CALCULATIONS")
show("-" * 60)

# Values supplied in Task 5
route_distance = 1200
agv_speed = 2

wifi_ap_spacing = 30
wifi_handover_ms = 150

fiveg_cell_coverage = 300
fiveg_handover_ms = 20

command_deadline_ms = 10

trip_duration = route_distance / agv_speed

# Handover counts per AGV
wifi_handovers = (route_distance // wifi_ap_spacing) - 1
fiveg_handovers = (route_distance // fiveg_cell_coverage) - 1

# Interruption per AGV
wifi_interruption_ms = wifi_handovers * wifi_handover_ms
fiveg_interruption_ms = fiveg_handovers * fiveg_handover_ms

# Fleet totals for 50 AGVs
fleet_wifi_handovers = number_of_agvs * wifi_handovers
fleet_5g_handovers = number_of_agvs * fiveg_handovers

fleet_wifi_interruption_ms = (
    number_of_agvs * wifi_interruption_ms
)

fleet_5g_interruption_ms = (
    number_of_agvs * fiveg_interruption_ms
)

show(f"Route Distance: {route_distance} metres")
show(f"AGV Speed: {agv_speed} m/s")
show(f"Trip Duration: {trip_duration:.2f} seconds")
show(f"Command Deadline: {command_deadline_ms} ms")

show("\nWI-FI 6")
show(f"Access Point Spacing: {wifi_ap_spacing} metres")
show(f"Handovers per AGV: {wifi_handovers}")
show(f"Handover Time: {wifi_handover_ms} ms")
show(f"Interruption per AGV: {wifi_interruption_ms} ms")
show(f"Deadline Exceeded: {wifi_handover_ms > command_deadline_ms}")

show("\nPRIVATE 5G")
show(f"Cell Coverage: {fiveg_cell_coverage} metres")
show(f"Handovers per AGV: {fiveg_handovers}")
show(f"Handover Time: {fiveg_handover_ms} ms")
show(f"Interruption per AGV: {fiveg_interruption_ms} ms")
show(f"Deadline Exceeded: {fiveg_handover_ms > command_deadline_ms}")

show("\nFLEET-WIDE TOTALS")
show(f"Wi-Fi Handover Events: {fleet_wifi_handovers}")
show(f"5G Handover Events: {fleet_5g_handovers}")
show(f"Wi-Fi Aggregate Interruption: {fleet_wifi_interruption_ms / 1000:.2f} seconds")
show(f"5G Aggregate Interruption: {fleet_5g_interruption_ms / 1000:.2f} seconds")


# ----------------------------------------------------------
# C. ORIGINAL VS MODIFIED DESIGN - NUMERICAL COMPARISON
# ----------------------------------------------------------

show("\n\nC. ORIGINAL VS MODIFIED DESIGN")
show("-" * 60)

show(f"{'Measurement':<35}{'Wi-Fi 6':>12}{'Private 5G':>13}")
show("-" * 60)

show(
    f"{'Handovers per AGV':<35}"
    f"{wifi_handovers:>12}"
    f"{fiveg_handovers:>13}"
)

show(
    f"{'Handover time (ms)':<35}"
    f"{wifi_handover_ms:>12}"
    f"{fiveg_handover_ms:>13}"
)

show(
    f"{'Total interruption (ms)':<35}"
    f"{wifi_interruption_ms:>12}"
    f"{fiveg_interruption_ms:>13}"
)

show(
    f"{'10 ms deadline exceeded':<35}"
    f"{str(wifi_handover_ms > command_deadline_ms):>12}"
    f"{str(fiveg_handover_ms > command_deadline_ms):>13}"
)

handover_reduction = (
    (wifi_interruption_ms - fiveg_interruption_ms)
    / wifi_interruption_ms
) * 100

show(f"\nReduction in interruption with 5G: {handover_reduction:.2f}%")


# ----------------------------------------------------------
# D. EVIDENCE-BASED NUMERICAL DEFENCE
# ----------------------------------------------------------

show("\n\nD. EVIDENCE-BASED COMPARISON")
show("-" * 60)

show(f"Original Plant Traffic: {original_plant_traffic:.2f} Mbps")
show(f"Additional AGV Traffic: {additional_agv_traffic:.2f} Mbps")
show(f"Revised Continuous Traffic: {revised_continuous_traffic:.2f} Mbps")
show(f"Revised Motion-Triggered Traffic: {revised_motion_traffic:.2f} Mbps")

show(f"\nOriginal 1 Gbps Utilisation: {original_1gbps_utilisation:.2f}%")
show(f"Revised 1 Gbps Utilisation: {revised_1gbps_utilisation:.2f}%")
show(f"Revised 10 Gbps Utilisation: {revised_10gbps_utilisation:.2f}%")

show(f"\nWi-Fi 6 Interruption per AGV: {wifi_interruption_ms} ms")
show(f"Private 5G Interruption per AGV: {fiveg_interruption_ms} ms")
show(f"Interruption Reduction: {handover_reduction:.2f}%")

show(f"\nWi-Fi 6 Handover vs Deadline: "
     f"{wifi_handover_ms} ms vs {command_deadline_ms} ms")

show(f"Private 5G Handover vs Deadline: "
     f"{fiveg_handover_ms} ms vs {command_deadline_ms} ms")

show(f"\nWi-Fi 6 Meets 10 ms Handover Deadline: "
     f"{wifi_handover_ms <= command_deadline_ms}")

show(f"Private 5G Meets 10 ms Handover Deadline: "
     f"{fiveg_handover_ms <= command_deadline_ms}")


# ----------------------------------------------------------
# SAVE RESULTS
# ----------------------------------------------------------

output_file = RESULTS_DIR / "task12_results.txt"

with open(output_file, "w", encoding="utf-8") as file:
    file.write("\n".join(results))

print(f"\nResults saved to: {output_file}")
