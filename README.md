# OpenCase — Chasis Abierto Modular de PC Impreso en 3D

Colección de modelos **3D en formato STL binario** para fabricar **OpenCase**, un chasis/gabinete abierto y modular de PC impreso en 3D con disposición vertical compacta (tarjeta madre al frente sobre separadores, tarjeta gráfica dedicada en la parte inferior, unidad de almacenamiento intermedia y fuente de alimentación ATX en la parte posterior), compuesto por base estructural, soporte vertical, módulos para botón de encendido y puertos USB, canasta de componentes (`V3`), organizador con soporte de antena y piezas rápidas de calibración/prueba.

<p align="center">
  <img src="images/opencase_frontal.jpg" alt="Vista frontal de OpenCase ensamblado" width="48%">
  <img src="images/opencase_lateral.jpg" alt="Vista lateral de OpenCase ensamblado" width="48%">
</p>

---

## Estado y Limitaciones

- **Estado actual del repositorio:** `v1.1.0` — Juego de 8 piezas `.stl` binarias validadas geométricamente en `modelos/` y fotografías de referencia del ensamblaje real en `images/`.
- **Contenido incluido:**
  - 6 piezas estructurales y modulares en `modelos/`.
  - 2 piezas de prueba de tolerancias y ángulos (`prueba de tapa.stl`, `test angulos.stl`).
  - Fotografías de referencia del chasis armado y en operación (`images/opencase_frontal.jpg` e `images/opencase_lateral.jpg`).
  - Pruebas automatizadas de integridad de mallas STL binarias y activos ([`tests/test_opencase_artifacts.py`](tests/test_opencase_artifacts.py)) y flujo de CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)).
- **Limitaciones conocidas:**
  - **Solo mallas STL:** El repositorio incluye actualmente los archivos `.stl` listos para impresión, pero aún no incluye los archivos CAD editables (`.step`, `.f3d`, `.fcstd`).
  - **Lista de tornillería y separadores:** El montaje real utiliza separadores metálicos (*standoffs*) para la tarjeta madre y tornillería estándar de PC; verifica diámetros de perforación en tu *slicer* o con las piezas de prueba antes de imprimir el conjunto completo.
  - **Orientación de impresión:** Las dimensiones reportadas abajo corresponden a la caja envolvente (*bounding box*) original exportada desde CAD; reorienta cada pieza en tu laminador sobre su cara plana mayor para minimizar soportes.

---

## Arquitectura Modular de Piezas

```mermaid
flowchart TB
    BASE["base.stl<br/>Estructura inferior<br/>165.0 × 45.1 × 179.0 mm"]
    SUP["soporte.stl<br/>Soporte estructural<br/>86.6 × 65.6 × 194.8 mm"]
    USB["caja USB_.stl<br/>Módulo de puertos USB<br/>110.1 × 39.5 × 112.3 mm"]
    PWR["caja encendido_.stl<br/>Módulo de encendido<br/>104.2 × 37.0 × 114.0 mm"]
    CAN["canasta V3.stl<br/>Canasta de alojamiento<br/>69.3 × 19.4 × 130.0 mm"]
    ORG["organizador y antena.stl<br/>Organizador + soporte antena<br/>103.0 × 4.0 × 163.2 mm"]

    BASE --- SUP
    BASE --- USB
    BASE --- PWR
    SUP --- CAN
    SUP --- ORG
```

### Estructura de carpetas

```text
.
├── .github/workflows/ci.yml              # CI: verificación de cabeceras y geometría STL binaria
├── images/                               # Fotografías de referencia del chasis ensamblado
│   ├── opencase_frontal.jpg              # Vista frontal (tarjeta madre, GPU y montaje)
│   └── opencase_lateral.jpg              # Vista lateral (distribución vertical y fuente ATX trasera)
├── modelos/                              # Modelos 3D listos para laminar (formato STL binario)
│   ├── base.stl                          # Base principal del chasis
│   ├── soporte.stl                       # Soporte estructural principal
│   ├── caja USB_.stl                     # Carcasa para módulo/hub USB
│   ├── caja encendido_.stl               # Carcasa para botón de encendido
│   ├── canasta V3.stl                    # Canasta/bandeja de componentes (rev. V3)
│   ├── organizador y antena.stl          # Placa organizadora y soporte de antena
│   ├── prueba de tapa.stl                # Pieza de prueba de ajuste de tapa
│   └── test angulos.stl                  # Pieza rápida de prueba de ángulos
├── tests/
│   └── test_opencase_artifacts.py        # Pruebas automatizadas de integridad STL y documentación
├── CHANGELOG.md                          # Registro de versiones
├── LICENSE                               # Licencia MIT
├── .gitignore                            # Exclusiones de archivos temporales y G-code
└── README.md                             # Este documento
```

---

## Inventario Técnico de Modelos (`modelos/`)

Todas las mallas han sido verificadas en formato **STL binario** y caben dentro de un volumen de impresión estándar de **`200 × 200 × 200 mm`** (dimensión máxima individual: `194.80 mm` en `soporte.stl`).

| Archivo | Categoría | Triángulos | Dimensiones CAD (X × Y × Z mm) | Tamaño |
| :--- | :--- | ---: | :--- | ---: |
| [`base.stl`](modelos/base.stl) | Estructura | 1,972 | `165.00 × 45.07 × 179.00` | 98.7 KB |
| [`soporte.stl`](modelos/soporte.stl) | Estructura | 1,568 | `86.64 × 65.57 × 194.80` | 78.5 KB |
| [`canasta V3.stl`](modelos/canasta%20V3.stl) | Alojamiento | 1,476 | `69.30 × 19.42 × 130.00` | 73.9 KB |
| [`caja USB_.stl`](modelos/caja%20USB_.stl) | Módulo I/O | 1,304 | `110.06 × 39.50 × 112.26` | 65.3 KB |
| [`caja encendido_.stl`](modelos/caja%20encendido_.stl) | Módulo Control | 1,004 | `104.19 × 36.95 × 114.00` | 50.3 KB |
| [`organizador y antena.stl`](modelos/organizador%20y%20antena.stl) | Gestión / RF | 884 | `102.99 × 4.00 × 163.20` | 44.3 KB |
| [`prueba de tapa.stl`](modelos/prueba%20de%20tapa.stl) | Prueba de ajuste | 376 | `38.98 × 2.50 × 88.00` | 18.9 KB |
| [`test angulos.stl`](modelos/test%20angulos.stl) | Calibración | 40 | `11.90 × 9.96 × 10.00` | 2.1 KB |

---

## Recomendaciones de Impresión 3D

1. **Calibración previa (recomendado):** Imprime primero `test angulos.stl` y `prueba de tapa.stl` para validar holguras, encajes y voladizos con tu filamento y boquilla antes de imprimir la base y el soporte.
2. **Material sugerido:**
   - **PETG** o **ASA/ABS** recomendado para soportar el calor generado por la fuente ATX, la GPU y el VRM de la tarjeta madre.
   - **PLA+** aceptable únicamente para prototipado o equipos de muy baja disipación térmica.
3. **Parámetros orientativos de laminado (*slicer*):**
   - Altura de capa: `0.20 mm` (boquilla `0.4 mm`).
   - Perímetros / paredes: `3`–`4` para rigidez estructural en `base.stl` y `soporte.stl` (soportan peso de tarjeta madre, GPU y PSU).
   - Relleno (*infill*): `20 %`–`30 %` (giroide o cúbico).

---

## Verificación Automatizada

Valida que los 8 archivos `.stl` existan, respeten la estructura binaria exacta (`84 + 50 × N` bytes) y que las fotografías de referencia sean válidas:

```bash
python3 -m unittest discover -s tests -v
```

---

## Licencia

Distribuido bajo licencia **MIT**. Consulta el archivo [`LICENSE`](LICENSE) para más detalles.
