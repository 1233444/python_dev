"""
Day of week feature module.

Displays the current day of the week (Monday-Sunday).

Example usage:
    from features.day_of_week import DayOfWeekDisplay

    # Assuming display object has current_time attribute
    DayOfWeekDisplay(display).display()
"""

from datetime import datetime


class DayOfWeekDisplay:
    """Displays day of week information.

    Args:
        display: DateTimeDisplay instance containing the current time

    Example:
        >>> DayOfWeekDisplay(display).display()
        Day of Week: Monday
    """

    def __init__(self, display):
        self.display = display

    def displayTimeDate(self):
        """Display the current day of week.

        Prints the full name of the current day (Monday-Sunday).
        """
        days = ["Monday", "Tuesday", "Wednesday", "Thursday",
               "Friday", "Saturday", "Sunday"]
        print(f"Day of Week: {days[self.display.current_time.weekday()]}")
