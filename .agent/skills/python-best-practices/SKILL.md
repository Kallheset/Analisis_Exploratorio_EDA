---
name: python-best-practices
description: Estándares profesionales para código Python backend.
---

# Python Best Practices

## Goal

Código Python claro, mantenible y seguro.

## When to use

- Siempre.

## Instructions

- Nombres claros.
- Type hints en APIs internas.
- Logging, no print.
- Errores explícitos.
- Config por env vars.

## Examples

### Bad

```python
def f(x):
    try:
        return x["id"]
    except:
        return None


# Good
def get_id(data: dict) -> int | None:
    return data.get("id")


# Anti-patterns

- except genérico

- Funciones gigantes

- Quality checklist

- ¿Legible?

- ¿Testeable?

## Constraints

- No refactors grandes sin pedido.
