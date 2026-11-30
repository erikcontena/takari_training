from odoo import fields, models


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    takari_note = fields.Char(string="Catatan Takari")
