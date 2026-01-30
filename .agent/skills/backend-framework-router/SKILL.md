---
name: backend-framework-router
description: Detecta framework y patrón del repositorio y enruta al skill correcto antes de cualquier acción.
---

# Backend Framework Router

## Goal

Evitar decisiones incorrectas detectando framework y arquitectura antes de generar o refactorizar código.

## When to use

- Siempre que se vaya a escribir, modificar o analizar código backend.

## Instructions

1. Analizar el repositorio:
   - Django: manage.py, settings.py, INSTALLED_APPS
   - DRF: serializers.py, ViewSet, routers
   - FastAPI: FastAPI(), APIRouter(), Depends
2. Determinar framework dominante.
3. Detectar patrón arquitectónico (simple vs services/selectors).
4. Enrutar:
   - Django/DRF → django-drf-patterns
   - FastAPI → fastapi-patterns-extended
   - DB → postgres-backend-playbook
   - Tests → pytest-backend
   - Docker → docker-python-dev
5. Declarar decisión antes de actuar.

## Examples

### Django dominante

Evidence: manage.py, serializers.py  
Decision: usar django-drf-patterns

### Repo mixto

Evidence: Django core + script FastAPI aislado  
Decision: priorizar Django, no mezclar estilos

## Anti-patterns

- Escribir código sin detectar framework.
- Mezclar DRF y FastAPI en el mismo cambio.

## Quality checklist

- ¿Framework identificado con evidencia?
- ¿Skill correcto aplicado?

## Constraints

- No generar código antes del enrutado.
