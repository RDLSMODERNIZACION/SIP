import unittest
from io import BytesIO
from unittest.mock import patch

from reportlab.pdfgen.canvas import Canvas

from app.services import pdf_service as pdf
from app.services.certificate_service import has_relief_test_data


class ValveSectionTests(unittest.TestCase):
    def test_defaults_and_real_data(self):
        defaults = dict(result=" APTO ", tolerance_percent="5.00", test_medium="Agua/Aire", seal_number="123")
        for row in (None, {}, defaults, dict(defaults, observations="  ")):
            self.assertFalse(has_relief_test_data(row))
        for field, value in (("opening_pressure", 0), ("leak_test_result", "OK"),
                             ("observations", "Revisar"), ("result", "NO APTO"),
                             ("reclosing_pressure", 8), ("tolerance_percent", 3)):
            self.assertTrue(has_relief_test_data(dict(defaults, **{field: value})))

    def test_valve_table_selection(self):
        cert = {"template_type": "relief_valve_set"}
        tests = [{"range_value": 100}]
        for valve, general, expected in [
            ({"result": "APTO", "tolerance_percent": 5, "seal_number": "123"}, tests, "general"),
            ({"opening_pressure": 0}, tests, "valve"),
            (None, [], "empty"),
        ]:
            with self.subTest(expected=expected), patch.object(
                pdf, "_draw_relief_section", return_value=0
            ) as specific, patch.object(pdf, "_draw_simple_pressure_table", return_value=0) as pressure:
                pdf._draw_page_2(Canvas(BytesIO()), cert, {"relief_valve_result": valve, "test_rows": general})
                self.assertEqual(specific.called, expected == "valve")
                self.assertEqual(pressure.called, expected == "general")
