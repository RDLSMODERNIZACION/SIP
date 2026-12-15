import unittest
from io import BytesIO
from unittest.mock import patch

from reportlab.pdfgen.canvas import Canvas

from app.services import pdf_service as pdf


class TorqueTests(unittest.TestCase):
    def test_torque_headers_and_multiple_readings(self):
        row = dict(pressure_label="PUNTO DE CORTE N°1", range_value=25,
                   unit="kgf·m", acceptance_criteria="A / B / C")
        with patch.object(pdf, "_table", return_value=0) as table, patch.object(
            pdf, "_p", side_effect=lambda value, *args: value
        ):
            pdf._draw_simple_pressure_table(Canvas(BytesIO()), [row], 600, torque=True)
        rows = next(call.args[1] for call in table.call_args_list if call.kwargs.get("header"))
        self.assertEqual(rows[0][:3], ["Punto de ensayo", "Torque de referencia", "Lecturas del instrumento"])
        self.assertEqual(rows[1][2], "A / B / C")
        self.assertIn("kgf·m", rows[1][1])
