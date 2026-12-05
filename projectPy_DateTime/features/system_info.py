"""
System info feature module.

Displays system information including OS name and platform details.

Example usage:
    from features.system_info import SystemInfoDisplay

    # Assuming display object has current_time attribute
    SystemInfoDisplay(display).display()
"""

import platform


class SystemInfoDisplay:
    """Displays system information.

    Args:
        display: DateTimeDisplay instance containing the current time

    Example:
        >>> SystemInfoDisplay(display).display()
        System: Windows
        Platform: Windows 10 Pro
    """

    def __init__(self, display):
        self.display = display

    def display(self):
        """Display system information.

        Prints the operating system name and platform details
        using the platform module.
        """
        os_name = platform.system()
        print(f"System: {os_name}")
        print(f"Platform: {platform.platform()}")
