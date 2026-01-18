"""
System Information Script

This script displays basic system information including hostname,
operating system, Python version, and current date/time.
Uses only Python standard library modules.
"""

import os
import sys
import platform
from datetime import datetime


def print_header():
    """Print the script header with decorative separators."""
    print("=" * 50)
    print("         SYSTEM INFORMATION REPORT")
    print("=" * 50)


def print_separator():
    """Print a section separator line."""
    print("-" * 50)


def get_hostname():
    """Retrieve and display the system hostname."""
    hostname = platform.node()
    print(f"Hostname:         {hostname}")


def get_os_info():
    """Retrieve and display operating system information."""
    os_name = platform.system()
    os_release = platform.release()
    print(f"Operating System: {os_name} {os_release}")


def get_python_version():
    """Retrieve and display the Python version."""
    python_version = sys.version.split()[0]
    print(f"Python Version:   {python_version}")


def get_current_datetime():
    """Retrieve and display the current date and time."""
    now = datetime.now()
    formatted_datetime = now.strftime("%Y-%m-%d %H:%M:%S")
    print(f"Current DateTime: {formatted_datetime}")


def main():
    """Main function to orchestrate the system info display."""
    print_header()
    print()

    # Display hostname
    get_hostname()

    # Display operating system information
    get_os_info()

    # Display Python version
    get_python_version()

    # Display current date and time
    get_current_datetime()

    print()
    print_separator()
    print("Report generated successfully.")
    print_separator()


if __name__ == "__main__":
    main()
