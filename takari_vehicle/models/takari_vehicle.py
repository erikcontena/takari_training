from odoo import _, api, fields, models
from odoo.exceptions import ValidationError, UserError


class TakariVehicle(models.Model):
    # A2 - model baru: _name membuat tabel baru takari_vehicle
    _name = "takari.vehicle"
    _inherit = ['mail.thread.main.attachment', 'mail.activity.mixin']
    _description = "Kendaraan Pelanggan"
    _order = "name"

    # A2 - field dasar (review Basic Day 1)
    name = fields.Char(string="Plat Nomor", required=True)
    brand = fields.Char(string="Merek")
    vehicle_type = fields.Char(string="Tipe")
    year = fields.Integer(string="Tahun")
    odometer = fields.Integer(string="Kilometer")
    partner_id = fields.Many2one("res.partner", string="Pemilik")
    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
    )
    active = fields.Boolean(default=True)

    # A6 - compute (tidak disimpan) dan pasangan One2many dari helpdesk.ticket.vehicle_id
    age = fields.Integer(string="Umur (tahun)", compute="_compute_age")
    ticket_ids = fields.One2many("helpdesk.ticket", "vehicle_id", string="Inquiry")
    ticket_count = fields.Integer(string="Jumlah Inquiry", compute="_compute_ticket_count")

    # A6 - SQL constraint: plat nomor unik per perusahaan
    _sql_constraints = [
        (
            "plate_company_uniq",
            "unique(name, company_id)",
            "Plat nomor ini sudah terdaftar di perusahaan ini.",
        ),
    ]

    @api.depends("year")
    def _compute_age(self):
        this_year = fields.Date.today().year
        for rec in self:
            print("test")
            rec.age = this_year - rec.year if rec.year else 0

    @api.depends("ticket_ids")
    def _compute_ticket_count(self):
        for rec in self:
            rec.ticket_count = len(rec.ticket_ids)

    # A6 - Python constraint
    @api.constrains("year")
    def _check_year(self):
        max_year = fields.Date.today().year + 1
        for rec in self:
            if rec.year and not 1980 <= rec.year <= max_year:
                raise ValidationError(_("Tahun kendaraan harus antara 1980 dan %s.", max_year))

    # A6 - onchange: hanya jalan di form, bukan saat import
    @api.onchange("name")
    def _onchange_name(self):
        if self.name:
            self.name = self.name.upper().strip()

    # A7 - smart button: buka daftar Inquiry kendaraan ini
    def action_view_tickets(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": _("Inquiry"),
            "res_model": "helpdesk.ticket",
            "view_mode": "list,form",
            "domain": [("vehicle_id", "=", self.id)],
            "context": {
                "default_vehicle_id": self.id,
                "default_partner_id": self.partner_id.id,
            },
        }
