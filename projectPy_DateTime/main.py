"""
Date & Time Display Application
A modular, extensible application for displaying date and time information.

Author: Claude Code
Created: 2026-11-30
"""

from datetime import datetime
import sys
import argparse
from typing import Optional, List

import platform


class DateTimeDisplay:
    """Core class for displaying date and time information."""

    def __init__(self, format_string: str = "%Y-%m-%d %H:%M:%S"):
        """
        Initialize the display with a custom format string.

        Args:
            format_string: Python datetime format string (e.g., "%Y-%m-%d %H:%M:%S")
        """
        self.format = format_string
        self.current_time = None

    def update(self):
        """Update the current time display."""
        self.current_time = datetime.now()

    def get_formatted_time(self) -> str:
        """Get the formatted time string."""
        if self.current_time is None:
            self.update()
        return self.current_time.strftime(self.format)

    def get_date_only(self) -> str:
        """Get date only (YYYY-MM-DD)."""
        if self.current_time is None:
            self.update()
        return self.current_time.strftime("%Y-%m-%d")

    def get_time_only(self) -> str:
        """Get time only (HH:MM:SS)."""
        if self.current_time is None:
            self.update()
        return self.current_time.strftime("%H:%M:%S")

    def get_date_and_time(self) -> str:
        """Get date and time combined."""
        return f"{self.get_date_only()} {self.get_time_only()}"


class FeatureManager:
    """Manages additional features that can be added to the display."""

    def __init__(self):
        self.enabled_features = []
        self._register_default_features()

    def _register_default_features(self):
        """Register default available features."""
        self.available_features = [
            "timezone",
            "day_of_week",
            "days_remaining",
            "weather",
            "clock_speed",
            "calendar_events",
            "system_info",
            "alarm",
        ]

    def enable_feature(self, feature_name: str):
        """Enable a specific feature."""
        if feature_name in self.available_features and feature_name not in self.enabled_features:
            self.enabled_features.append(feature_name)

    def is_feature_enabled(self, feature_name: str) -> bool:
        """Check if a feature is enabled."""
        return feature_name in self.enabled_features

    def get_all_features(self) -> list:
        """Get list of all enabled features."""
        return self.enabled_features.copy()


class DateTimeApp:
    """Main application class that combines display and features."""

    def __init__(self, format_string: str = "%Y-%m-%d %H:%M:%S"):
        """Initialize the application."""
        self.display = DateTimeDisplay(format_string)
        self.features = FeatureManager()
        self.update_interval = 1.0  # seconds

    def run(self):
        """Main application loop."""
        print("=" * 50)
        print("Date & Time Display Application")
        print("=" * 50)
        print("Commands: q=quit, f=<feature>=toggle feature, h=help")
        print("-" * 50)

        while True:
            try:
                # Display core information first
                self.display.update()
                print(f"\n{self.display.get_formatted_time()}")
                print("-" * 30)

                # Get user input
                user_input = input("\nCommand: ").strip().lower()

                if user_input == "q":
                    print("\nExiting application...")
                    break

                elif user_input == "h":
                    # Show help
                    print("\nHelp:")
                    print("  q - Quit the application")
                    print("  f <feature> - Toggle feature on/off")
                    print("  h - Show this help")
                    print()
                    print("Available features:")
                    for feat in self.features.available_features:
                        status = "[✓]" if feat in self.features.enabled_features else "[ ]"
                        print(f"  {status} {feat}")
                    print()

                elif user_input.startswith("f "):
                    # Enable/disable feature
                    feature_name = user_input[2:].strip().lower()
                    self.features.enable_feature(feature_name)
                    print(f"Feature '{feature_name}' is now {'enabled' if feature_name in self.features.enabled_features else 'disabled'}")

                # Display enabled features

                # Display enabled features by calling their display methods
                for feature in self.features.enabled_features:
                    if feature == "timezone":
                        from features.timezone import TimezoneDisplay
                        TimezoneDisplay(self.display).displayTimeDate()
                    elif feature == "day_of_week":
                        from features.day_of_week import DayOfWeekDisplay
                        DayOfWeekDisplay(self.display).displayTimeDate()
                    elif feature == "days_remaining":
                        from features.days_remaining import DaysRemainingDisplay
                        DaysRemainingDisplay(self.display).displayTimeDate()
                    elif feature == "weather":
                        from features.weather import WeatherDisplay
                        WeatherDisplay(self.display).displayTimeDate()
                    elif feature == "clock_speed":
                        from features.clock_speed import ClockSpeedDisplay
                        ClockSpeedDisplay(self.display).displayTimeDate()
                    elif feature == "calendar_events":
                        from features.calendar_events import CalendarEventsDisplay
                        CalendarEventsDisplay(self.display).displayTimeDate()
                    elif feature == "system_info":
                        from features.system_info import SystemInfoDisplay
                        SystemInfoDisplay(self.display).displayTimeDate()
                    elif feature == "alarm":
                        from features.alarm import AlarmDisplay
                        AlarmDisplay(self.display).displayTimeDate()

                # Display available features for extension
                print("\nAvailable Features:")
                for feat in self.features.available_features:
                    status = "[✓]" if feat in self.features.enabled_features else "[ ]"
                    print(f"  {status} {feat}")

                print("=" * 50)

            except EOFError:
                print("\n\nExiting application...")
                break


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Date & Time Display Application",
        formatter_class=argparse.HelpFormatter,
        epilog="""
Commands:
  q              - Quit the application
  f <feature>    - Toggle feature on/off
  h              - Show this help

Available features:
  timezone       - Display current timezone
  day_of_week   - Display current day of week
  days_remaining - Days remaining in current year
  weather        - Weather information (placeholder)
  clock_speed    - Clock speed/AM-PM indicator
  calendar_events - Calendar events (placeholder)
  system_info   - System information
  alarm          - Alarm system (placeholder)
""",
    )

    parser.add_argument(
        "--format",
        type=str,
        default="%Y-%m-%d %H:%M:%S",
        help="Datetime format string (default: '%%Y-%%m-%%d %%H:%%M:%%S')"
    )

    parser.add_argument(
        "--enable-feature",
        dest="enable_features",
        nargs="+",
        default=[],
        help="Enable specific features (can be specified multiple times)"
    )

    return parser.parse_args()


def main():
    """Entry point for the application."""
    args = parse_arguments()

    app = DateTimeApp(format_string=args.format)
    app.features.enable_feature(*args.enable_features)
    app.run()


if __name__ == "__main__":
    main()
