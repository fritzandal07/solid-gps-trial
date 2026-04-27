# Fleet Dashboard Challenge

A Python script that generates a self-contained HTML dashboard for visualizing fleet device status.

## How to Run

1. Ensure `fleet_status.csv` is in the same directory
2. Run:

   python fleet_dashboard.py

3. Open `fleet_dashboard.html` in any browser

---

## Features

- Interactive map with devices plotted using GPS coordinates
- Color-coded statuses for quick visual identification
- Device table showing battery, status, location, and last seen time
- Summary counts for fleet status overview
- Handles invalid or inconsistent data safely (e.g. missing coordinates, negative battery, future timestamps)

---

## My Approach

### 1. How I used AI
I used AI as a development assistant to speed up parts of the implementation, mainly for scaffolding the CSV parser, generating the initial HTML structure, and helping design the Leaflet map integration. I did not rely on it blindly — I reviewed every part of the generated code, debugged issues such as coordinate parsing and map tile loading, and adjusted the logic to meet the requirements. I also used AI to explore edge cases like missing or invalid GPS data, but ensured the final implementation was fully understood and manually verified before submission.

### 2. Colour / Status Logic
I mapped device statuses to colors to make fleet health immediately understandable:
- active → green (normal operation)
- idle → orange (inactive but not critical)
- offline → red (critical / unreachable)
- low_battery → yellow (warning state)

This prioritization helps surface operational risks quickly.

### 3. What I would add in a real product
For a production system, I would add real-time updates using WebSockets so the dashboard reflects live device status without requiring refresh. I would also implement alerting rules (e.g. notify when a device is offline for more than a defined threshold) and clustering on the map to handle larger fleets efficiently.

---

## Notes

- Built using Python standard library only (no third-party packages)
- Output is a single self-contained HTML file
- Designed for simplicity, clarity, and immediate usability