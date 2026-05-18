# Modulo de Pedidos

Backend FastAPI para responder as requisicoes do modulo de pedidos.

Integracao oficial:

- Servico: `pedidos-service`
- Porta: `5007`
- Gateway: `/api/pedidos/`
- Eventos publicados: `pedido_criado`, `pedido_atualizado`

## Desenvolvimento local

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 5007 --reload
```

## Docker

```powershell
copy .env.example .env
docker compose up -d --build
```

## Validacao

```powershell
curl http://localhost:5007/health
curl http://localhost/api/pedidos/health
```

## Endpoints iniciais

- `GET /`
- `GET /ping`
- `GET /health`
