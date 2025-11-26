import requests
import json
import os
from urllib.parse import urljoin

# Helper function to create folders
def create_folders():
    os.makedirs("data", exist_ok=True)

# Validate URL
def validate_url(url):
    if not url.startswith("http"):
        print("Invalid URL. Ensure it starts with http:// or https://")
        return False
    return True

# Fetch data from endpoint
def fetch_endpoint(base_url, headers, endpoint, method="GET", timeout=10):
    url = urljoin(base_url, endpoint)
    try:
        if method == "POST":
            response = requests.post(url, headers=headers, timeout=timeout)
        else:
            response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch {url}: {e}")
        return None

# Save data to JSON
def save_to_json(data, filepath):
    with open(filepath, "w") as json_file:
        json.dump(data, json_file, indent=4)
    print(f"Data saved to JSON: {filepath}")

# Main program
def main():
    create_folders()

    base_url = ""
    api_key = ""

    if not validate_url(base_url) or not api_key:
        print("Error: Valid URL and API key are required.")
        return

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # Updated endpoints list - removed deprecated error_log and fixed check_config
    endpoints = {
        "Configuration": ("/api/config", "GET"),
        "Events": ("/api/events", "GET"),
        "Services": ("/api/services", "GET"),
        "States": ("/api/states", "GET"),
        "Check Config": ("/api/config/core/check_config", "POST"),
    }

    selected = {"endpoints": list(endpoints.keys())}

    if not selected or not selected.get("endpoints"):
        print("No endpoints selected. Exiting.")
        return

    for option in selected["endpoints"]:
        endpoint, method = endpoints[option]
        data = fetch_endpoint(base_url, headers, endpoint, method=method)
        if data is not None:
            filename = f"{option.replace(' ', '_').lower()}.json"
            filepath = os.path.join("data", filename)
            save_to_json(data, filepath)

if __name__ == "__main__":
    main()
