import requests
import json
import os
import sys
from urllib.parse import urljoin
from datetime import datetime

# Helper function to create folders
def create_folders():
    os.makedirs("data", exist_ok=True)

# Validate URL
def validate_url(url):
    if not url.startswith(("http://", "https://")):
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
    with open(filepath, "w", encoding="utf-8") as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)
    print(f"✓ Data saved to: {filepath}")

# Load configuration from file or environment variables
def load_config():
    config = {
        "base_url": os.getenv("HASS_URL"),
        "api_key": os.getenv("HASS_TOKEN")
    }

    # Try loading from config file
    config_file = "config.json"
    if os.path.exists(config_file):
        try:
            with open(config_file, "r") as f:
                file_config = json.load(f)
                config.update(file_config)
        except Exception as e:
            print(f"Warning: Could not load config file: {e}")

    return config

# Create a sample config file
def create_sample_config():
    sample = {
        "base_url": "http://homeassistant.local:8123",
        "api_key": "YOUR_LONG_LIVED_ACCESS_TOKEN_HERE"
    }
    with open("config.json.example", "w") as f:
        json.dump(sample, f, indent=4)
    print("Created config.json.example - rename to config.json and add your credentials")

# Main program
def main():
    create_folders()

    # Load configuration
    config = load_config()
    base_url = config.get("base_url")
    api_key = config.get("api_key")

    # Validate configuration
    if not base_url or not api_key:
        print("Error: Missing configuration!")
        print("\nYou can provide credentials via:")
        print("1. Environment variables: HASS_URL and HASS_TOKEN")
        print("2. A config.json file with 'base_url' and 'api_key' fields")
        create_sample_config()
        sys.exit(1)

    if not validate_url(base_url):
        print(f"Error: Invalid base_url: {base_url}")
        sys.exit(1)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # Test API connection first
    print(f"Connecting to Home Assistant at {base_url}...")
    test_data = fetch_endpoint(base_url, headers, "/api/")
    if test_data is None:
        print("Error: Could not connect to Home Assistant API")
        print("Please check your base_url and api_key")
        sys.exit(1)

    # Get version from /api/config instead
    version_data = fetch_endpoint(base_url, headers, "/api/config")
    ha_version = version_data.get('version', 'unknown') if version_data else 'unknown'
    print(f"✓ Connected! Home Assistant version: {ha_version}\n")

    # Endpoints to fetch
    endpoints = {
        "Configuration": ("/api/config", "GET"),
        "Events": ("/api/events", "GET"),
        "Services": ("/api/services", "GET"),
        "States": ("/api/states", "GET"),
        "Check Config": ("/api/config/core/check_config", "POST"),
    }

    # Fetch all endpoints
    successful = 0
    failed = 0

    for name, (endpoint, method) in endpoints.items():
        print(f"Fetching {name}...", end=" ")
        data = fetch_endpoint(base_url, headers, endpoint, method=method)

        if data is not None:
            filename = f"{name.replace(' ', '_').lower()}.json"
            filepath = os.path.join("data", filename)
            save_to_json(data, filepath)
            successful += 1
        else:
            failed += 1

    # Create a summary file
    summary = {
        "export_date": datetime.now().isoformat(),
        "home_assistant_url": base_url,
        "home_assistant_version": ha_version,
        "endpoints_successful": successful,
        "endpoints_failed": failed,
        "files_created": [f for f in os.listdir("data") if f.endswith(".json")]
    }

    save_to_json(summary, os.path.join("data", "export_summary.json"))

    print(f"\n{'='*50}")
    print(f"Export complete: {successful} successful, {failed} failed")
    print(f"Files saved in: {os.path.abspath('data')}")
    print(f"{'='*50}")

if __name__ == "__main__":
    main()
