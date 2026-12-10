.PHONY: doctor up down ps logs clean test help
 
doctor:
				python3 --version
				docker --version
				docker compose version
				git --version
				make --version
 
up:
				docker compose up -d
 
down:
				docker compose down
 
ps:
				docker compose ps
 
logs:
				docker compose logs -f --tail=100
 
clean:
				docker compose down -v --remove-orphans
 
test:
				python3 -m pytest -q
 
help:
				@echo "Available commands:"
				@echo "  make doctor  - Check required local tools"
				@echo "  make up      - Start local infrastructure in the background"
				@echo "  make down    - Stop local infrastructure"
				@echo "  make ps      - Show running Compose services"
				@echo "  make logs    - Follow recent Compose service logs"
				@echo "  make clean   - Stop services and remove local volumes"
				@echo "  make test    - Run Python tests quietly"
				@echo "  make help    - Show this help message"