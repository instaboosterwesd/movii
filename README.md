# NetMirror API Client

Python client and FastAPI server for the NetMirror search and video extraction endpoints.

## Files

| File | Description |
|------|-------------|
| `netmirror_api.py` | Standalone CLI script for search + video links |
| `server.py` | FastAPI REST server (deployable to Railway) |
| `index.html` | Browser-based frontend (served by FastAPI) |
| `requirements.txt` | Python dependencies |
| `railway.json` | Railway deployment config |
| `Procfile` | Alternative process definition |
| `Dockerfile` | Docker deployment option |

## Local Usage

### CLI Script
```bash
pip install -r requirements.txt
python netmirror_api.py "wednesday"
```

### FastAPI Server
```bash
pip install -r requirements.txt
python server.py
# Server runs on http://localhost:8000
# Open browser to see the HTML frontend
# API endpoints:
#   GET  /api/search?q=<query>
#   POST /api/video?id=<content_id>&stream_domain=<optional>
```

## Railway Deployment

### Option 1: GitHub + Railway Dashboard
1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub repo
3. Railway auto-detects Python and uses `railway.json` / `Procfile`
4. Done — your API is live at `https://<your-project>.up.railway.app`

### Option 2: Railway CLI
```bash
npm i -g @railway/cli
railway login
railway init
railway up
```

### Option 3: Docker
```bash
railway deploy --dockerfile Dockerfile
```

## API Examples

### Search
```bash
curl "https://your-app.up.railway.app/api/search?q=wednesday"
```

Response:
```json
{
  "status": "n",
  "type": 1,
  "head": "Top Searches",
  "searchResult": [
    {"id": "81231974", "t": "Wednesday"},
    ...
  ]
}
```

### Get Video Link
```bash
curl -X POST "https://your-app.up.railway.app/api/video?id=81231974"
```

Response:
```json
{
  "dlUrl": "https://...",
  "status": "success",
  "errorMsg": ""
}
```

## Notes

- The upstream API (`net52.cc`) may require specific headers (User-Agent, X-Requested-With) which are included automatically.
- `stdata` parameter is base64-encoded content ID.
- This is a proxy — respect the upstream service's terms of use.