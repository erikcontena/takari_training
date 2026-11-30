{
    "name": "Takari SPK - Kunci Jawaban Hari 1",
    "version": "18.0.1.0.0",
    "summary": "Kunci jawaban praktik Hari 1: SPK di atas Repair Order, group, ACL, record rule multi-company, server action cek akses",
    "description": """
Kunci jawaban praktik Hari 1 (H1 Desain Solusi & Arsitektur Modul).

Bagian 1: field jenis SPK di repair.order + inherit view form, list, search.
Bagian 2: group Reviewer / Final Approver, model spk.approver.config,
ACL, record rule multi-company, dan server action Cek Akses Hari 1
untuk mengecek hasil tanpa menulis test.
Latihan A (check_company pada team_id) juga ada di modul ini.
Latihan B ada di modul terpisah: takari_spk_kunci_latihan_b.
""",
    "author": "Falinwa",
    "website": "https://www.falinwa.com",
    "license": "LGPL-3",
    "category": "Training",
    "depends": [
        # helpdesk_repair membawa helpdesk, repair, stock dan relasi Inquiry <-> SPK
        "helpdesk_repair",
    ],
    "data": [
        # urutan penting: group dulu, baru ACL yang merujuk group, baru view dan menu
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/repair_order_views.xml",
        "views/spk_approver_config_views.xml",
        # pengganti test otomatis: dijalankan manual dari menu Action di SPK
        "data/ir_actions_server_data.xml",
    ],
    "installable": True,
    "application": False,
}
