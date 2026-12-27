# Changelog

Todos los cambios notables de **OpenCase** se documentarán en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.1.0] - 2026-12-26

### Agregado
- Fotografías de referencia del chasis ensamblado (`images/opencase_frontal.jpg` e `images/opencase_lateral.jpg`) sin metadatos EXIF.
- Verificación automatizada de cabeceras JPEG para las imágenes en `tests/test_opencase_artifacts.py`.

### Cambiado
- Actualización de `README.md` integrando las vistas frontal y lateral del OpenCase armado con tarjeta madre, GPU y fuente ATX trasera.

## [1.0.0] - 2026-12-26

### Agregado
- 8 modelos 3D en formato STL binario dentro de `modelos/`: `base.stl`, `soporte.stl`, `canasta V3.stl`, `caja USB_.stl`, `caja encendido_.stl`, `organizador y antena.stl`, `prueba de tapa.stl` y `test angulos.stl`.
- Documentación técnica completa con inventario dimensional de piezas y guía de impresión (`README.md`), licencia `MIT` y `.gitignore`.
- Pruebas automatizadas de integridad geométrica STL (`tests/test_opencase_artifacts.py`) y flujo CI (`.github/workflows/ci.yml`).
