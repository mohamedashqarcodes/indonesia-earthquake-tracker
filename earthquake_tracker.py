"""Indonesia Earthquake Proximity Alert System.

Checks real-time earthquake data from the USGS API against a user's
location in Indonesia (looked up by postal code via GeoNames).
Prints an alert for any earthquake within 100km of the given location.

Usage:
    python earthquake_tracker.py

Requirements:
    - Free GeoNames account: https://www.geonames.org/login
    - Replace GEONAMES_USERNAME with your own username
"""

import requests
from geopy.distance import geodesic


# ── Configuration ──────────────────────────────────────────────────────────────

GEONAMES_USERNAME = "your_geonames_username"  # Register free at geonames.org
ALERT_RADIUS_KM = 100
MIN_MAGNITUDE = 4.0

# Bounding box covering Indonesia
INDONESIA_BOUNDS = {
    "minlatitude": -11,
    "maxlatitude": 6,
    "minlongitude": 95,
    "maxlongitude": 141,
}


# ── Location lookup ─────────────────────────────────────────────────────────────

def get_user_location(postalcode: str) -> tuple[float, float] | None:
    """Convert an Indonesian postal code to GPS coordinates via GeoNames.

    Args:
        postalcode: 5-digit Indonesian postal code.

    Returns:
        tuple[float, float]: (latitude, longitude) if found, else None.
    """
    url = (
        f"http://api.geonames.org/postalCodeSearchJSON"
        f"?postalcode={postalcode}&country=ID&maxRows=1&username={GEONAMES_USERNAME}"
    )
    response = requests.get(url).json()

    if not response.get("postalCodes"):
        return None

    lat = response["postalCodes"][0]["lat"]
    lng = response["postalCodes"][0]["lng"]
    return (lat, lng)


# ── Earthquake data ─────────────────────────────────────────────────────────────

def fetch_earthquakes() -> list:
    """Fetch recent earthquake data for Indonesia from the USGS API.

    Returns:
        list: List of GeoJSON earthquake feature dictionaries.
    """
    params = {
        "format": "geojson",
        "minmagnitude": MIN_MAGNITUDE,
        **INDONESIA_BOUNDS,
    }
    response = requests.get(
        "https://earthquake.usgs.gov/fdsnws/event/1/query",
        params=params
    ).json()
    return response.get("features", [])


# ── Proximity check ─────────────────────────────────────────────────────────────

def check_proximity(user_coords: tuple, earthquakes: list) -> int:
    """Check all fetched earthquakes against the user's location.

    Prints an alert for each earthquake within the configured radius.

    Args:
        user_coords: (latitude, longitude) of the user's location.
        earthquakes: List of GeoJSON earthquake features from USGS.

    Returns:
        int: Number of earthquakes detected within the alert radius.
    """
    alerts = 0
    print(f"\nChecking {len(earthquakes)} earthquakes across Indonesia...")

    for quake in earthquakes:
        q_lon = quake["geometry"]["coordinates"][0]
        q_lat = quake["geometry"]["coordinates"][1]
        magnitude = quake["properties"]["mag"]
        place = quake["properties"]["place"]

        distance = geodesic(user_coords, (q_lat, q_lon)).km

        if distance <= ALERT_RADIUS_KM:
            print(
                f"⚠️  ALERT — Magnitude {magnitude} | "
                f"{distance:.1f}km away | {place}"
            )
            alerts += 1

    return alerts


# ── Main entry point ────────────────────────────────────────────────────────────

def run(postalcode: str) -> None:
    """Validate input, fetch earthquake data, and report proximity alerts.

    Args:
        postalcode: 5-digit Indonesian postal code entered by the user.
    """
    if not postalcode.isdigit() or len(postalcode) != 5:
        print("Invalid format. Please enter a 5-digit Indonesian postal code.")
        return

    coords = get_user_location(postalcode)
    if coords is None:
        print("Postal code not found. Please check and try again.")
        return

    print(f"Location confirmed: {coords[0]:.4f}°N, {coords[1]:.4f}°E")

    earthquakes = fetch_earthquakes()
    alerts = check_proximity(coords, earthquakes)

    if alerts == 0:
        print(f"\n✅  No earthquakes detected within {ALERT_RADIUS_KM}km of your location.")
    else:
        print(
            f"\n{alerts} earthquake(s) detected nearby. "
            "Stay informed and follow local emergency advisories."
        )


if __name__ == "__main__":
    postalcode = input("Enter your Indonesian postal code (5 digits): ")
    run(postalcode)
