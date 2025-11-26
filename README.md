# HASS to JSON

A small helper script to export Home Assistant data (e.g., sensors, entities, and configurations) into JSON files. This is particularly useful when you want to upload your Home Assistant data into an LLM (Large Language Model) to enable automation creation, data analysis, or to let the LLM know your entity and sensor names.

This tool is designed to make it easier for users to interact with their Home Assistant setups and provide their entity data for external use, such as LLM-assisted automation suggestions.

## Features

- Export Home Assistant API data (entities, services, events, configuration, etc.) into JSON files
- Secure credential management via config file or environment variables
- Automatic connection testing and version detection
- Export summary with metadata for tracking
- UTF-8 support for international characters
- Organized output in `/data` folder

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/juliuswms/hass-to-json.git
   cd hass-to-json
   ```

2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `config.json` file (recommended) or set environment variables:
   ```bash
   cp config.json.example config.json
   # Edit config.json with your credentials
   ```

## Configuration

### Option 1: Config File (Recommended)

Create a `config.json` file in the project root:

```json
{
    "base_url": "http://homeassistant.local:8123",
    "api_key": "YOUR_LONG_LIVED_ACCESS_TOKEN_HERE"
}
```

**Important:** Add `config.json` to your `.gitignore` to keep credentials secure!

### Option 2: Environment Variables

```bash
export HASS_URL="http://homeassistant.local:8123"
export HASS_TOKEN="YOUR_LONG_LIVED_ACCESS_TOKEN_HERE"
```

## Usage

Run the script:
```bash
python main.py
```

The script will:
1. Connect to your Home Assistant instance
2. Display the detected Home Assistant version
3. Export data from all available endpoints
4. Save JSON files to the `data/` directory
5. Create an `export_summary.json` with metadata

### Exported Data

The following endpoints are exported:
- **Configuration** - Home Assistant configuration details
- **Events** - Available event types
- **Services** - All available services
- **States** - Current state of all entities
- **Check Config** - Configuration validation results

## Requirements

- Python 3.7 or later
- Home Assistant instance with API access enabled
- A valid Long-Lived Access Token from Home Assistant

## Generating a Long-Lived Access Token

1. Log into your Home Assistant instance
2. Click on your profile (bottom left)
3. Scroll down to "Long-Lived Access Tokens"
4. Click "Create Token"
5. Give it a name (e.g., "HASS to JSON")
6. Copy the token and save it in your `config.json`

## Output

All exported data is saved in the `data/` directory:
```
data/
├── configuration.json
├── events.json
├── services.json
├── states.json
├── check_config.json
└── export_summary.json
```

The `export_summary.json` includes:
- Export timestamp
- Home Assistant version
- Success/failure counts
- List of created files

## Contributing

If you find any issues or have suggestions for improvement, feel free to open an issue or submit a pull request. Contributions are welcome!

## License

This project is licensed under the MIT License. See the LICENSE file for details.
