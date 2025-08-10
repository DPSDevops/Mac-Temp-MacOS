## Temperature Monitor Pro (macOS)

Menu bar temperature and system monitor for macOS. Clean, lightweight, and easy to install.

![Menu Bar Screenshot](./Screenshot%202025-08-11%20at%2000.25.05.png)

### Features
- 🌡️ **Temperature**: Estimated CPU temperature in the menu bar
- 💨 **Fan**: Fan speed (estimated; optional admin-based reading)
- 💾 **Memory**: RAM usage overview
- 🔔 **Alerts**: High temperature notifications with threshold control
- 📊 **History**: Quick temperature history summary
- 🌡️ **Units**: °C / °F toggle

## Install

### A) Local editable install (recommended for development)
```bash
python3 -m pip install -e .
# Run
python3 -m tempmonitor.cli pro
```

### B) User install
```bash
python3 -m pip install --user .
# If PATH does not include user scripts, run via module:
python3 -m tempmonitor.cli pro
```

### Simple mode
```bash
python3 -m tempmonitor.cli simple
```

If you prefer scripts:
```bash
./run_pro.sh      # full featured
./run_simple.sh   # simple
```

## Configuration
Optional config file path: `~/.config/temp-monitor-pro/config.json`

Supported preferences:
- `temperature_unit`: `"celsius" | "fahrenheit"`
- `alert_threshold`: number (°C)
- `update_interval`: number (seconds)
- `show_cpu`, `show_memory`, `show_fan`, `enable_logging`: booleans
- `admin_access`: boolean (enables fan reads via powermetrics if available)

Example:
```json
{
  "version": "1.0.0",
  "preferences": {
    "temperature_unit": "celsius",
    "alert_threshold": 75,
    "update_interval": 3,
    "show_cpu": true,
    "show_memory": true,
    "show_fan": true,
    "enable_logging": true,
    "admin_access": false
  }
}
```

## Uninstall
```bash
python3 -m pip uninstall tempmonitor-pro
```

## Requirements
- macOS 10.15+
- Python 3.9+

## Notes
- On Apple Silicon, exact temperature sensors are restricted; the app provides intelligent estimates by default. Granting admin access allows additional attempts to read fan sensors.

## License
MIT

## Repository
GitHub: `https://github.com/DPSDevops/Mac-Temp-MacOS.git` ([repo is currently empty per GitHub UI](https://github.com/DPSDevops/Mac-Temp-MacOS.git))