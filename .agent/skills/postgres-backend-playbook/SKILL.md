---
name: postgres-backend-playbook
description: Buenas prácticas PostgreSQL para backend Python: diseño, índices, queries eficientes y anti-patrones comunes.
---

# PostgreSQL Backend Playbook

## Goal

Mejorar rendimiento y diseño de la capa de datos sin introducir riesgos innecesarios.

## Instructions

- Identificar ORM o SQL directo.
- Detectar N+1 y consultas pesadas.
- Proponer índices con justificación.
- Usar `EXPLAIN` cuando aplique.

## Constraints

- No operaciones destructivas sin confirmación.
- Cambios mínimos y seguros.
