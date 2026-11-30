from odoo import fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    takari_note = fields.Char(string="Catatan Takari")

    # SO -> Invoice: hook standar yang menyiapkan nilai baris invoice
    def _prepare_invoice_line(self, **optional_values):
        res = super()._prepare_invoice_line(**optional_values)  # 1. panggil standar dulu
        res["takari_note"] = self.takari_note                   # 2. tambah nilai kita
        return res                                               # 3. kembalikan hasilnya

    # SO -> Delivery (langkah 1 dari 2): masukkan nilai ke "values" procurement
    def _prepare_procurement_values(self, group_id=False):
        values = super()._prepare_procurement_values(group_id=group_id)
        values["takari_note"] = self.takari_note
        return values
