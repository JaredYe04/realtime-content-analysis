# Realtime Content Analysis

## Dev

```shell
uv sync
cp .env.example .env
uv run --env-file .env fastapi dev main.py
```

## Build docker

```shell
docker buildx build --platform=linux/amd64 -t musecr.azurecr.cn/content-ai/realtime-content-analysis:vx.x.x. .
```
