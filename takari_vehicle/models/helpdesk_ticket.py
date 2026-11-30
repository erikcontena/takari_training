from odoo import fields, models


class HelpdeskTicket(models.Model):
    # A7 - inherit model standar: _inherit tanpa _name = tambah kolom ke helpdesk_ticket
    _inherit = "helpdesk.ticket"

    vehicle_id = fields.Many2one(
        "takari.vehicle",
        string="Kendaraan",
        # '=?' : kalau pelanggan kosong, semua kendaraan boleh dipilih
        domain="[('partner_id', '=?', partner_id)]",
    )
    # related: ikut nilai di kendaraan, tidak disimpan di tiket
    vehicle_odometer = fields.Integer(related="vehicle_id.odometer", string="Kilometer")
