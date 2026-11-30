from odoo import fields, models

SPK_TYPES = [
    ("inhouse", "Inhouse"),
    ("external", "External Vendor"),
    ("storing", "Storing"),
    ("extend", "Extend"),
]


class RepairOrder(models.Model):
    # BAGIAN 1 - langkah 4
    # SPK = repair.order standar. Tidak ada _name baru dan daftar state tidak diubah,
    # jadi relasi ke Inquiry (ticket_id), part (move_ids) dan tombol standar tetap jalan.
    _inherit = "repair.order"

    # required + default: saat modul diinstall, SPK lama otomatis terisi "inhouse".
    # tracking: perubahan jenis SPK tercatat di chatter (repair.order sudah mail.thread).
    spk_type = fields.Selection(
        selection=SPK_TYPES,
        string="SPK Type",
        default="inhouse",
        required=True,
        tracking=True,
    )
