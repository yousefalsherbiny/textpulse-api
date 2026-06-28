**TextPulse API**

TextPulse is a high-performance Document Digitization Platform designed to process unstructured documents into searchable digital assets using an asynchronous, event-driven architecture.

Key Features
Asynchronous Processing: Utilizes Celery with Redis for background OCR tasks to ensure the API remains responsive.

Real-Time Updates: Uses WebSockets for instant user notification once document processing is complete.

Microservices Ready: Built with FastAPI, PostgreSQL, and Redis, containerized using Docker for seamless deployment.

Prerequisites
Docker Desktop installed and running.

Git installed.

How to Run Locally
Clone the repository:

Bash
git clone https://github.com/YOUR_USERNAME/textpulse-api.git
cd textpulse-api
Start the project:
Simply run the following command to build and launch all containers (API, Worker, Database, and Redis):

Bash
docker compose up --build
Access the API:

Open your browser and go to: http://localhost:8000/docs

Use the Swagger UI to upload documents and test the Real-Time WebSocket notifications.

Deployment & Demo
Deployed Version: [Link to your Azure deployment]

Video Demo: [Link to your YouTube demo video]

Tech Stack
Framework: FastAPI

Background Tasks: Celery & Redis

Database: PostgreSQL

Infrastructure: Docker & Docker Compose