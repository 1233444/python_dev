"""
Clock speed feature module.

Displays the current clock speed (AM/PM indicator).

Example usage:
    from features.clock_speed import ClockSpeedDisplay

    # Assuming display object has current_time attribute
    ClockSpeedDisplay(display).display()
"""

from datetime import datetime


class ClockSpeedDisplay:
    """Displays clock speed information.

    Args:
        display: DateTimeDisplay instance containing the current time

    Example:
        >>> ClockSpeedDisplay(display).display()
        Clock Speed: PM
    """

    def __init__(self, display):
        self.display = display

    def display(self):
        """Display the current clock speed.

        Prints the AM/PM indicator from the current time.
        """
        speed = self.display.current_time.strftime("%p")
        print(f"Clock Speed: {speed}")
