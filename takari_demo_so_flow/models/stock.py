from odoo import fields, models


class StockMove(models.Model):
    _inherit = "stock.move"

    takari_note = fields.Char(string="Catatan Takari")


class StockRule(models.Model):
    _inherit = "stock.rule"

    # SO -> Delivery (langkah 2 dari 2): stock.rule menyalin key ini dari "values" ke stock.move
    def _get_custom_move_fields(self):
        fields_list = super()._get_custom_move_fields()
        fields_list.append("takari_note")
        return fields_list
