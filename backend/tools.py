import httpx

ELEVATION_URL  = "https://api.open-meteo.com/v1/elevation"
REVERSE_GEO_URL = "https://nominatim.openstreetmap.org/reverse"
LOW_ELEVATION_THRESHOLD_M = 10.0


def get_environmental_data(latitude: float, longitude: float) -> dict:
    """
    Given lat/lon coordinates:
    1. Reverse-geocodes them to a human-readable area name via Nominatim.
    2. Fetches terrain elevation from Open-Meteo.

    Raises RuntimeError on failure so the agent handles it explicitly.
    """
    # ── Reverse geocode ───────────────────────────────────────────────────────
    try:
        geo = httpx.get(
            REVERSE_GEO_URL,
            params={"lat": latitude, "lon": longitude, "format": "json"},
            headers={"User-Agent": "SpongeCityAuditor/1.0"},
            timeout=15,
        )
        geo.raise_for_status()
        geo_data = geo.json()
        address = geo_data.get("address", {})
        # Build a readable name: suburb/neighbourhood + city
        parts = [
            address.get("suburb") or address.get("neighbourhood") or address.get("county", ""),
            address.get("city") or address.get("town") or address.get("state", ""),
        ]
        location_name = ", ".join(p for p in parts if p) or geo_data.get("display_name", f"{latitude},{longitude}")
    except Exception as exc:
        raise RuntimeError(f"Reverse geocoding failed for ({latitude}, {longitude}): {exc}") from exc

    # ── Elevation ─────────────────────────────────────────────────────────────
    try:
        elev = httpx.get(
            ELEVATION_URL,
            params={"latitude": latitude, "longitude": longitude},
            timeout=15,
        )
        elev.raise_for_status()
        elevations = elev.json().get("elevation")
    except Exception as exc:
        raise RuntimeError(f"Elevation request failed for ({latitude}, {longitude}): {exc}") from exc

    if not elevations:
        raise RuntimeError("Elevation API returned no data.")

    elevation_m: float = elevations[0]

    return {
        "location_name": location_name,
        "latitude": latitude,
        "longitude": longitude,
        "elevation_m": elevation_m,
        "low_elevation_flag": elevation_m < LOW_ELEVATION_THRESHOLD_M,
    }