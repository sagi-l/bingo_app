# 🚀 Bingo — War Edition

A fun bingo card app built for a team dealing with wartime rocket alerts in Israel.
Each page load shuffles the squares randomly. The centre square is always fixed.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the server
python app.py
```

Open your browser at: http://localhost:5000

## Production (on your server)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8070 app:app
```

## Docker

```bash
docker build -t bingo-app:latest .
docker run -p 8070:8070 bingo-app:latest
```

## Kubernetes (k3s)

```bash
# Load image into k3s local registry
docker save bingo-app:latest | sudo k3s ctr images import -

# Deploy
kubectl apply -f rbac.yaml
kubectl apply -f k8s.yaml

# Update after a new build
docker build -t bingo-app:latest .
docker save bingo-app:latest | sudo k3s ctr images import -
kubectl rollout restart deployment/bingo -n marina
```

## How it works

- Every page load = a new random shuffle of the squares
- The centre square (שרדתי לספר! / "I survived to tell the story!") is always fixed and pre-marked
- Click a square to mark / unmark it
- Complete a full row, column, or diagonal = BINGO! 🎉
- Multiple bingos supported — keep playing after the first one
- Save your winning card as a PNG image
- "New card" button reloads with a fresh shuffle
