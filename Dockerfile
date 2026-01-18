# Use Python 3.11 slim image as the base
# The slim variant is smaller and contains only essential packages
FROM python:3.11-slim

# Set the working directory inside the container
# All subsequent commands will run from this directory
WORKDIR /app

# Copy the Python script from host to the container's working directory
COPY system_info.py .

# Set the default command to run when the container starts
# This executes our system info script using Python
CMD ["python", "system_info.py"]
