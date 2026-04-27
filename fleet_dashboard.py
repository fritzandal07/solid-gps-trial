import csv
from datetime import datetime

INPUT_FILE = "fleet_status.csv"
OUTPUT_FILE = "fleet_dashboard.html"

STATUS_COLORS = {
    "active": "green",
    "idle": "orange",
    "offline": "red",
    "low_battery": "yellow"
}


def time_ago(last_seen_str):
    fmt = "%Y-%m-%d %H:%M:%S"
    last_seen = datetime.strptime(last_seen_str, fmt)
    now = datetime.now()
    diff = now - last_seen

    seconds = int(diff.total_seconds())
    if seconds < 0:
        return "in the future"
    if seconds < 60:
        return f"{seconds} sec ago"
    elif seconds < 3600:
        return f"{seconds // 60} min ago"
    elif seconds < 86400:
        return f"{seconds // 3600} hr ago"
    else:
        return f"{seconds // 86400} day(s) ago"


def load_data():
    devices = []
    counts = {
        "active": 0,
        "idle": 0,
        "offline": 0,
        "low_battery": 0
    }

    with open(INPUT_FILE, newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            try:
                status = row["status"].strip()

                lat = row["lat"].strip()
                lon = row["lon"].strip()

                # skip broken rows
                if not lat or not lon:
                    continue

                counts[status] += 1

                battery = row["battery_pct"].strip()

                if battery == "":
                    battery = 0
                else:
                    battery = int(battery)

                # clamp invalid values
                if battery < 0:
                    battery = 0
                elif battery > 100:
                    battery = 100

                devices.append({
                    "device_id": row["device_id"],
                    "name": row["name"],
                    "status": status,
                    "battery_pct": battery,
                    "lat": float(lat),
                    "lon": float(lon),
                    "last_seen": time_ago(row["last_seen"]),
                    "location": row["location"]
                })

            except Exception:
                continue

    return devices, counts


def generate_html(devices, counts):
    device_js = ""
    table_rows = ""

    for d in devices:
        color = STATUS_COLORS.get(d["status"], "gray")

        device_js += f"""
        {{
            name: "{d['name']}",
            lat: {d['lat']},
            lon: {d['lon']},
            status: "{d['status']}",
            color: "{color}"
        }},
        """

        table_rows += f"""
        <tr>
            <td>{d['name']}</td>
            <td style="color:{color}; font-weight:bold;">{d['status']}</td>
            <td>{d['battery_pct']}%</td>
            <td>{d['last_seen']}</td>
            <td>{d['location']}</td>
        </tr>
        """

    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Fleet Dashboard</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet/dist/leaflet.js"></script>

    <style>
        body {{
            font-family: Arial;
            margin: 0;
            padding: 0;
        }}
        #map {{
            height: 400px;
        }}
        .summary {{
            display: flex;
            gap: 20px;
            padding: 10px;
            background: #f4f4f4;
        }}
        .card {{
            padding: 10px;
            background: white;
            border-radius: 8px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        td, th {{
            border: 1px solid #ddd;
            padding: 8px;
        }}
    </style>
</head>

<body>

<h2 style="padding:10px;">Fleet Dashboard</h2>

<div class="summary">
    <div class="card">Active: {counts['active']}</div>
    <div class="card">Idle: {counts['idle']}</div>
    <div class="card">Offline: {counts['offline']}</div>
    <div class="card">Low Battery: {counts['low_battery']}</div>
</div>

<div id="map"></div>

<h3 style="padding:10px;">Device List</h3>

<table>
    <tr>
        <th>Name</th>
        <th>Status</th>
        <th>Battery</th>
        <th>Last Seen</th>
        <th>Location</th>
    </tr>
    {table_rows}
    </table>

    <script>
        const devices = [{device_js}];

        const map = L.map('map').setView([-25.2744, 133.7751], 4);

        L.tileLayer('https://{{s}}.basemaps.cartocdn.com/light_all/{{z}}/{{x}}/{{y}}{{r}}.png', {{
            subdomains: 'abcd',
            maxZoom: 19,
            attribution: '&copy; OpenStreetMap & CARTO'
        }}).addTo(map);

        devices.forEach(d => {{
            L.circleMarker([d.lat, d.lon], {{
                radius: 6,
                color: d.color,
                fillOpacity: 0.8
            }})
            .addTo(map)
            .bindPopup(`<b>${{d.name}}</b><br>Status: ${{d.status}}`);
        }});
    </script>

</body>
</html>
"""

    return html


def main():
    devices, counts = load_data()
    html = generate_html(devices, counts)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Generated {OUTPUT_FILE}")


if __name__ == "__main__":
    main()