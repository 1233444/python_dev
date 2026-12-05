"""
Days remaining feature module.

Displays the number of days remaining in the current year until December 31st.

Example usage:
    from features.days_remaining import DaysRemainingDisplay

    # Assuming display object has current_time attribute
    DaysRemainingDisplay(display).display()
"""

from datetime import datetime


class DaysRemainingDisplay:
    """Displays days remaining in the year.

    Args:
        display: DateTimeDisplay instance containing the current time

    Example:
        >>> DaysRemainingDisplay(display).display()
        Days Remaining in Year: 150
    """

    def __init__(self, display):
        self.display = display

    def displayTimeDate(self):
        """Display days remaining in the year.

        Calculates and prints the number of days from now until
        December 31st of the current year.
        """
        now = self.display.current_time
        end_of_year = datetime(now.year, 12, 31, 23, 59, 59)
        remaining = (end_of_year - now).days
        print(f"Days Remaining in Year: {remaining}")
