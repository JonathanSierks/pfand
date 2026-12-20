# PFAND

Gym commitment app: deposit money, check in at the gym, get it back.

## Structure

- `app/` – mobile app (Expo / React Native, TypeScript)
- `backend/` – API (FastAPI, Python)
- `docker-compose.yml` – starts Postgres and the backend locally

## Run locally

Backend and database:

    docker compose up --build

Then open http://localhost:8000/health and http://localhost:8000/docs

App:

    cd app
    npx expo start

Scan the QR code with the iPhone camera (Expo Go must be installed).

## Notes

- The phone cannot reach `localhost` of the Mac. Use the Mac's local IP instead:
  `ipconfig getifaddr en0` → e.g. `http://192.168.178.42:8000`
- Dependencies in `backend/requirements.txt` are not pinned yet.
  After the first working build, pin them: `docker compose exec backend pip freeze`
