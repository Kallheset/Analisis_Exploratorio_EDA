---
name: fastapi-patterns-extended
description: Patrones profesionales para FastAPI: routers, dependencias, Pydantic schemas, manejo de errores y estructura modular.
---

# FastAPI Patterns

## Goal

Crear endpoints FastAPI claros, tipados y coherentes con el proyecto existente.

## Instructions

- Usar `APIRouter`.
- Separar schemas de endpoints.
- Usar `Depends` para auth y recursos compartidos.
- Manejar errores con `HTTPException`.
- Respetar sync/async según el repo.

## Constraints

- No usar patrones Django/DRF.
- No usar async si el proyecto es sync.
