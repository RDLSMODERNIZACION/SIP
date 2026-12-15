import unittest

from app.services.certificate_service import populated_test_rows


class GeneralTestRowsTests(unittest.TestCase):
    def test_sip_183(self):
        readings = [{"range_value": 15000}] + [
            {"range_value": value, "acceptance_criteria": str(reading)}
            for value, reading in [(1850, 1846), (3750, 3746), (7500, 7496), (15000, 15000)]
        ]
        extras = [
            dict(pressure_label=f"PRESIÓN DE PRUEBA N°{i}", range_value=None, unit="PSI",
                 acceptance_criteria="", result="POSITIVO", observations="OK")
            for i in range(6, 21)
        ]
        self.assertEqual(populated_test_rows(readings + extras), readings)

    def test_partial_zero_and_qualitative(self):
        blank = dict(pressure_label="PRESION DE PRUEBA Nº7", result=" positivo ", observations="OK")
        rows = [
            dict(blank, range_value=0), dict(blank, acceptance_criteria="0"),
            dict(blank, result="NEGATIVO"), dict(blank, observations="Revisar"),
            dict(blank, pressure_label="Inspección visual"),
        ]
        self.assertEqual(populated_test_rows([{}, blank] + rows), rows)
