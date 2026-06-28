.PHONY: sync dev start stop restart logs status delete

# Install/update dependencies from pyproject.toml + uv.lock
sync:
	uv sync

# Run locally with auto reload
dev: sync
	uv run uvicorn main:app --reload

# Start with PM2
start: sync
	pm2 start ecosystem.config.json

# Restart PM2 app (after syncing dependencies)
restart: sync
	pm2 restart fastapi-app

# Stop PM2 app
stop:
	pm2 stop fastapi-app

# Delete PM2 app from PM2
delete:
	pm2 delete fastapi-app