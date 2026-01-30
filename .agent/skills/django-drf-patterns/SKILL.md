---
name: django-drf-patterns
description: Patrones profesionales para Django REST Framework usados en equipos backend.
---

# Django DRF Patterns

## Goal

Crear APIs DRF mantenibles, performantes y consistentes.

## When to use

- Endpoints DRF
- Refactors de vistas
- Optimización ORM

## Instructions

- Views delgadas.
- Validación en serializers.
- Lógica de negocio en services.
- CRUD con ModelViewSet.
- Optimizar ORM siempre.

## Examples

### CRUD optimizado

```python
class BookViewSet(ModelViewSet):
    queryset = Book.objects.select_related("author")
    serializer_class = BookSerializer


# services.py
def publish_book(book: Book) -> None:
    if book.is_published:
        raise ValueError("Already published")

"""
queryset = Order.objects.prefetch_related("items")

Anti-patterns

Lógica en la view

Queries en loops

Serializers pesados

Quality checklist

¿View < 100 líneas?

¿Queries optimizadas?

¿Lógica testeable?

Constraints

No usar patrones FastAPI.

"""
