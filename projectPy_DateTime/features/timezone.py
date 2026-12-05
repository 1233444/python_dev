"""
Timezone feature module.

Displays the current timezone information (e.g., "EST +0000").

Example usage:
    from features.timezone import TimezoneDisplay

    # Assuming display object has current_time attribute
    TimezoneDisplay(display).display()
"""

from datetime import datetime


class TimezoneDisplay:
    """Displays timezone information.

    Args:
        display: DateTimeDisplay instance containing the current time

    Example:
        >>> TimezoneDisplay(display).display()
        Timezone: EST +0000
    """

    def __init__(self, display):
        self.display = display

    def show(self):
        """Display the current timezone.

        Prints the timezone offset and abbreviation.
        """
        tz = self.display.current_time.strftime("%Z %z")
        print(f"Timezone: {tz}")
