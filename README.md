This project demonstrates a multi-container Docker application using Docker Compose.

It consists of:
	•	A Backend API that returns random jokes
	•	A Frontend web app that calls the backend and displays the joke
	•	Both containers run on the same custom Docker network
Architecture
Frontend (Flask)
   |
   | HTTP request (Docker network)
   ↓
Backend (Flask API)
	•	Frontend: Exposed on port 8080
	•	Backend: Internal service on port 5000
	•	Network: Custom Docker bridge network jokernet
Project Structure
project3-multicontainer/
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── templates/
│       └── index.html
├── docker-compose.yml
└── README.md

How to Run the Application
Build and start containers
docker compose up -d --build
Verify containers are running
docker compose ps
Expected reaction:
 Jokes-backend---up
 Jokes-frontend--up
Access the Application
Frontend
http://localhost:8080
Click “Get Random Joke” to fetch a joke from the backend API.
Backend API (internal)
The backend runs inside the Docker network and exposes:
	•	GET /joke → Returns a random joke
	•	GET /health → Health check endpoint
The frontend connects using:
http://backend:5000

Docker Network
Both containers runs on a custom Docker network
docker network ls
docker network inspect jokernet
This confirms
-Frontend and backend are attached to the same network
Services can communicate using container names
--Screenshots Included
The repository contains screenshots showing the following:
-Runninmg container(docker composeps)
-custom docker network
-Frontend web interface displaying jokes
-Backend/Frontend communication
Technologies Used
 Python
 flask
 Docker
 Docker compose
Author
Eunice Olajumoke
