import struct
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MODELOS_DIR = ROOT_DIR / "modelos"

EXPECTED_STLS = [
    "base.stl",
    "caja USB_.stl",
    "caja encendido_.stl",
    "canasta V3.stl",
    "organizador y antena.stl",
    "prueba de tapa.stl",
    "soporte.stl",
    "test angulos.stl",
]


class TestOpenCaseArtifacts(unittest.TestCase):
    """Pruebas de integridad geométrica de los archivos STL y documentación de OpenCase."""

    def test_required_documentation_files_exist(self):
        for name in ("README.md", "CHANGELOG.md", "LICENSE", ".gitignore"):
            path = ROOT_DIR / name
            with self.subTest(file=name):
                self.assertTrue(path.is_file(), f"Falta archivo: {path}")
                self.assertGreater(path.stat().st_size, 0, f"Archivo vacío: {path}")

    def test_binary_stl_files_are_valid(self):
        self.assertTrue(MODELOS_DIR.is_dir(), "Falta la carpeta modelos/")
        for stl_name in EXPECTED_STLS:
            path = MODELOS_DIR / stl_name
            with self.subTest(file=stl_name):
                self.assertTrue(path.is_file(), f"Falta modelo STL: {stl_name}")
                raw = path.read_bytes()
                self.assertGreater(len(raw), 84, f"STL demasiado pequeño: {stl_name}")
                tri_count = struct.unpack("<I", raw[80:84])[0]
                self.assertGreater(tri_count, 0, f"STL sin triángulos: {stl_name}")
                expected_size = 84 + tri_count * 50
                self.assertEqual(
                    len(raw),
                    expected_size,
                    f"Tamaño binario inconsistente en {stl_name}: {len(raw)} != {expected_size}",
                )


if __name__ == "__main__":
    unittest.main()
