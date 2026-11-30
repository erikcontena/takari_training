{
    "name": "Takari Vehicle - Latihan A Hari 2",
    "version": "18.0.1.0.0",
    "summary": "Latihan membuat modul dari nol: data kendaraan pelanggan + kendaraan di Inquiry",
    "author": "Falinwa",
    "website": "https://www.falinwa.com",
    "license": "LGPL-3",
    "category": "Training",
    "depends": [
        # helpdesk: karena langkah A7 menambah field Kendaraan ke helpdesk.ticket (Inquiry)
        "helpdesk",
    ],
    "data": [
        # urutan: hak akses dulu, lalu view (action harus ada sebelum menu yang memanggilnya)
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/takari_vehicle_views.xml",
        "views/helpdesk_ticket_views.xml",
    ],
    "installable": True,
    "application": False,
}
