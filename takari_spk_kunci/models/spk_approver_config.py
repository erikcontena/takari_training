from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

LEVELS = [
    ("review", "Reviewer"),
    ("final", "Final Approver"),
]


class SpkApproverConfig(models.Model):
    # BAGIAN 2 - langkah 2
    # Satu-satunya model baru Hari 1: daftar approver SPK per perusahaan dan per level.
    _name = "spk.approver.config"
    _description = "SPK Approver"
    _order = "company_id, level, user_id"
    # LATIHAN A: aktifkan pengecekan relasi lintas perusahaan untuk field check_company=True
    _check_company_auto = True


    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        index=True,
        default=lambda self: self.env.company,
    )
    level = fields.Selection(LEVELS, string="Level", required=True)
    user_id = fields.Many2one(
        "res.users",
        string="Approver",
        required=True,
        # hanya membatasi pilihan di form; pengecekan di server ada di _check_user_company
        domain="[('share', '=', False), ('company_ids', 'in', company_id)]",
    )
    # LATIHAN A: tim Helpdesk dari perusahaan lain akan ditolak Odoo saat create/write
    team_id = fields.Many2one(
        "helpdesk.team",
        string="Helpdesk Team",
        check_company=True,
    )
    active = fields.Boolean(default=True)

    _sql_constraints = [
        (
            "company_level_user_uniq",
            "unique(company_id, level, user_id)",
            "This user is already an approver at this level for this company.",
        ),
    ]

    @api.constrains("user_id", "company_id")
    def _check_user_company(self):
        # domain di field hanya untuk tampilan; import/API tetap harus dicegah di server
        for rec in self:
            if rec.company_id not in rec.user_id.company_ids:
                raise ValidationError(
                    _(
                        "Approver %(user)s has no access to company %(company)s.",
                        user=rec.user_id.name,
                        company=rec.company_id.name,
                    )
                )
