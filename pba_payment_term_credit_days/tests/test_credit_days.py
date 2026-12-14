from odoo import Command
from odoo.tests.common import TransactionCase


class TestPaymentTermCreditDays(TransactionCase):

    def _create_term(self, lines):
        return self.env["account.payment.term"].create({
            "name": "Test credit days",
            "line_ids": [Command.create(vals) for vals in lines],
        })

    def test_immediate_payment(self):
        term = self._create_term([{
            "value": "percent",
            "value_amount": 100,
            "nb_days": 0,
            "delay_type": "days_after",
        }])
        self.assertEqual(term.credit_days, 0)

    def test_single_line(self):
        term = self._create_term([{
            "value": "percent",
            "value_amount": 100,
            "nb_days": 30,
            "delay_type": "days_after",
        }])
        self.assertEqual(term.credit_days, 30)

    def test_multiple_lines_uses_latest_due_date(self):
        term = self._create_term([
            {
                "value": "percent",
                "value_amount": 30,
                "nb_days": 0,
                "delay_type": "days_after",
            },
            {
                "value": "percent",
                "value_amount": 70,
                "nb_days": 60,
                "delay_type": "days_after",
            },
        ])
        self.assertEqual(term.credit_days, 60)

    def test_recomputes_when_line_changes(self):
        term = self._create_term([{
            "value": "percent",
            "value_amount": 100,
            "nb_days": 15,
            "delay_type": "days_after",
        }])
        self.assertEqual(term.credit_days, 15)
        term.line_ids.nb_days = 45
        self.assertEqual(term.credit_days, 45)
