# Indonesia Earthquake Proximity Alert

A real-time earthquake proximity alert tool for Indonesia. Enter any Indonesian postal code and the script fetches live seismic data from the USGS Earthquake Hazards Program, calculates the geodesic distance from your location to each recent earthquake, and alerts you to any within 100km.

---

## Features

- Real-time earthquake data from the USGS API (magnitude ≥ 4.0)
- Indonesian location lookup from postal code via the GeoNames API
- Geodesic distance calculation using geopy
- Configurable alert radius and magnitude threshold

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| requests | HTTP API calls to USGS and GeoNames |
| geopy | Geodesic (great-circle) distance calculation |

---

## Setup

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Get a free GeoNames account**

Register at [geonames.org](https://www.geonames.org/login) and replace `GEONAMES_USERNAME` in `earthquake_tracker.py` with your own username. The free tier is sufficient.

---

## Run

```bash
python earthquake_tracker.py
```

You will be prompted to enter a 5-digit Indonesian postal code.

---

## Configuration

All thresholds are defined as constants at the top of `earthquake_tracker.py`:

| Constant | Default | Description |
|----------|---------|-------------|
| `ALERT_RADIUS_KM` | 100 | Alert radius in kilometres |
| `MIN_MAGNITUDE` | 4.0 | Minimum earthquake magnitude to check |
| `INDONESIA_BOUNDS` | Full country bbox | Geographic bounding box for the USGS query |

---

## Data Sources

- **Earthquake data:** [USGS Earthquake Hazards Program](https://earthquake.usgs.gov/fdsnws/event/1/)
- **Location data:** [GeoNames Postal Code API](https://www.geonames.org/export/web-services.html)
