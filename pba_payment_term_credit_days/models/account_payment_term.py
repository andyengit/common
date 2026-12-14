from odoo import api, fields, models


class AccountPaymentTerm(models.Model):
    _inherit = "account.payment.term"

    credit_days = fields.Integer(
        string="Días de crédito",
        compute="_compute_credit_days",
        help="Número máximo de días de crédito otorgados por este término de pago, "
        "contado desde la fecha de la factura hasta el vencimiento más lejano. "
        "Para plazos referidos a fin de mes se toma la fecha actual como referencia.",
    )

    @api.depends(
        "line_ids.nb_days",
        "line_ids.delay_type",
        "line_ids.days_next_month",
    )
    def _compute_credit_days(self):
        today = fields.Date.context_today(self)
        for term in self:
            days = [
                max(0, (line._get_due_date(today) - today).days)
                for line in term.line_ids
            ]
            term.credit_days = max(days, default=0)
