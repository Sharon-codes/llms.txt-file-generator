# Docker Setup for Siftly AI Web

## Quick Start

1. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

2. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

## Individual Container Commands

### Backend Only
```bash
cd backend
docker build -t siftly-backend .
docker run -p 5000:5000 siftly-backend
```

### Frontend Only
```bash
cd frontend
docker build -t siftly-frontend .
docker run -p 3000:3000 siftly-frontend
```

## Development Mode

For development with hot reload:
```bash
# Backend (with volume mounting)
docker run -p 5000:5000 -v $(pwd)/backend:/app siftly-backend

# Frontend (use npm start instead of build)
cd frontend
npm start
```

## Production Deployment

The Docker setup is configured for production:
- Frontend serves optimized build
- Backend runs in production mode
- Both services restart automatically

## Environment Variables

You can customize the setup by creating a `.env` file:
```env
FLASK_ENV=production
BACKEND_PORT=5000
FRONTEND_PORT=3000
```

## Troubleshooting

- If you get permission errors, try: `sudo docker-compose up --build`
- To rebuild completely: `docker-compose down && docker-compose up --build`
- View logs: `docker-compose logs -f`