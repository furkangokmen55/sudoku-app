# Sudoku Çözücü

FastAPI tabanlı modern sudoku çözücü web uygulaması.

## Kurulum

```bash
pip install -r requirements.txt
```

## Çalıştırma

```bash
uvicorn main:app --reload
```

Tarayıcıda `http://localhost:8000` adresini aç.

## Deploy (ücretsiz)

### Railway
```bash
# railway.toml dosyası oluştur:
# [build]
# builder = "NIXPACKS"
# [deploy]
# startCommand = "uvicorn main:app --host 0.0.0.0 --port $PORT"
railway up
```

### Render
- `render.yaml` ile otomatik deploy
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Fly.io
```bash
fly launch
fly deploy
```

## API

`POST /api/solve`

```json
// İstek
{ "board": "530070000600195000..." }  // 81 karakter, boş = 0

// Yanıt
{ "solved": "534678912672195348..." }
```

## Dosya yapısı

```
sudoku-app/
├── main.py          # FastAPI uygulaması + API endpoint
├── solver.py        # Sudoku çözme algoritması
├── requirements.txt
└── templates/
    └── index.html   # Tek sayfalık frontend
```
