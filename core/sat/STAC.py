import os
import requests
import json
from datetime import datetime, timedelta

def get_latest_sentinel_image(lat: float, lon: float, save_dir: str = "satellite_intel"):
    """
    Finds and downloads the most recent Sentinel-2 satellite image for a given coordinate.
    Does not drop or truncate lines.
    """
    print(f"📡 Initiating orbital scan for coordinates: {lat}, {lon}...")

    # Ensure the target directory exists
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    # Calculate a bounding box (approx 5km around the target)
    delta = 0.05
    bbox = [lon - delta, lat - delta, lon + delta, lat + delta]

    # Look at the last 30 days to ensure we catch a clear pass
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=30)
    time_range = f"{start_date.strftime('%Y-%m-%dT%H:%M:%SZ')}/{end_date.strftime('%Y-%m-%dT%H:%M:%SZ')}"

    # Element 84 Earth Search API (Free Public STAC for Sentinel-2)
    stac_url = "https://earth-search.aws.element84.com/v1/search"

    payload = {
        "collections": ["sentinel-2-l2a"],
        "bbox": bbox,
        "datetime": time_range,
        "limit": 1, # We only want the absolute newest image
        "query": {
            "eo:cloud_cover": {"lt": 20} # Filter out images that are mostly clouds
        }
    }

    try:
        # 1. Query the catalog
        response = requests.post(stac_url, json=payload)
        response.raise_for_status()
        data = response.json()

        if not data.get("features"):
            print("❌ No clear satellite passes found in the last 30 days.")
            return None

        latest_pass = data["features"][0]
        capture_time = latest_pass["properties"]["datetime"]

        # 2. Extract the rendered visual image URL
        # We use the 'rendered_preview' which is a pre-processed true-color JPG
        assets = latest_pass.get("assets", {})
        if "rendered_preview" in assets:
            image_url = assets["rendered_preview"]["href"]
        elif "thumbnail" in assets:
             image_url = assets["thumbnail"]["href"]
        else:
            print("❌ Raw data found, but no pre-rendered preview is available.")
            return None

        # 3. Download the actual image file
        print(f"✅ Found clear pass from {capture_time}. Downloading...")
        img_response = requests.get(image_url, stream=True)
        img_response.raise_for_status()

        # Format filename: LAT_LON_YYYYMMDD.jpg
        safe_time = capture_time.split("T")[0]
        filename = f"intel_{lat}_{lon}_{safe_time}.jpg"
        filepath = os.path.join(save_dir, filename)

        with open(filepath, 'wb') as f:
            for chunk in img_response.iter_content(chunk_size=8192):
                f.write(chunk)

        print(f"🎯 Satellite intelligence secured: {filepath}")
        return filepath

    except Exception as e:
        print(f"❌ Orbital link failed: {str(e)}")
        return None

# --- Test the Scanner ---
if __name__ == "__main__":
    # Example: Central Cairo
    get_latest_sentinel_image(35.0444, 34.2357)
