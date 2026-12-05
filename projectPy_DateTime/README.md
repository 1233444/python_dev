# Date & Time Display Application

A modular, extensible Python application for displaying date and time information with support for additional features.

## Features

- **Core Display**: Shows formatted date and time
- **Extensible Architecture**: Easy to add new features without modifying core code
- **Customizable Format**: Supports any Python datetime format string
- **Available Features**:
  - Timezone display
  - Day of week
  - Days remaining in year
  - Weather integration (placeholder)
  - Clock speed indicator
  - Calendar events (placeholder)
  - System information
  - Alarm system (placeholder)

## Installation

No external dependencies required. Uses only Python standard library.

## Usage

Run the application:

```bash
python main.py
```

**Commands:**
- `q` - Quit the application
- Press `Ctrl+C` to exit forcefully

## Extending the Application

### Adding New Features

1. Create a new feature class in `features/` directory
2. Register it in `FeatureManager.available_features`
3. Implement the feature logic in the `run()` method

### Example: Adding a Temperature Display

Create `features/temperature.py`:

```python
class TemperatureDisplay:
    def get_temperature(self):
        # Your temperature logic here
        return "25°C"
    
    def display(self):
        print(f"Temperature: {self.get_temperature()}")
```

Register in `main.py`:

```python
from features.temperature import TemperatureDisplay

# In FeatureManager._register_default_features():
self.available_features.append("temperature")

# In DateTimeApp.run():
if "temperature" in self.features.enabled_features:
    temp = TemperatureDisplay()
    temp.display()
```

## Custom Format

Change the display format by modifying the `format_string` parameter:

```python
app = DateTimeApp(format_string="%d/%m/%Y %I:%M %p")  # MM/DD/YYYY 12:00 AM/PM
```

## License

MIT License
