## ============================================================
## Makefile — padronizar_cockpith
## ============================================================

.PHONY: run test docker-build docker-run clean

## Executa o pipeline localmente (requer .venv ativo)
run:
	python src/main.py

## Roda a suíte de testes
test:
	pytest tests/ -v

## Build da imagem Docker
docker-build:
	docker build -t cockpith-processor .

## Executa via Docker montando os diretórios locais
docker-run:
	docker run --rm \
		-v "$(PWD)/raw_data:/app/raw_data" \
		-v "$(PWD)/data_processed:/app/data_processed" \
		-v "$(PWD)/auditoria.log:/app/auditoria.log" \
		cockpith-processor

## Remove arquivos gerados
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
