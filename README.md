# Python Docker Demo

## Project Description

A demo project for practicing Python, Git, and Docker basics. This repository serves as a learning environment to understand how these technologies work together in a development workflow.

## Technologies Used

- **Python** - Programming language for application development
- **Git** - Version control system for tracking changes
- **Docker** - Containerization platform for consistent deployment environments

## How to Run

### Prerequisites

- Python 3.x installed
- Docker installed (optional, for containerized execution)
- Git installed

### Running Locally

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd python-docker-demo
   ```

2. Run the Python application:
   ```bash
   python app.py
   ```

### Running with Docker

1. Build the Docker image:
   ```bash
   docker build -t python-docker-demo .
   ```

2. Run the container:
   ```bash
   docker run python-docker-demo
   ```
