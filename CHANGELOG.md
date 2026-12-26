# Changelog

Todos los cambios notables de **OpenCase** se documentarán en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-26

### Agregado
- 8 modelos 3D en formato STL binario dentro de `modelos/`: `base.stl`, `soporte.stl`, `canasta V3.stl`, `caja USB_.stl`, `caja encendido_.stl`, `organizador y antena.stl`, `prueba de tapa.stl` y `test angulos.stl`.
- Documentación técnica completa con inventario dimensional de piezas y guía de impresión (`README.md`), licencia `MIT` y `.gitignore`.
- Pruebas automatizadas de integridad geométrica STL (`tests/test_opencase_artifacts.py`) y flujo CI (`.github/workflows/ci.yml`).
