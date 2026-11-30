# takari_spk_kunci — Kunci jawaban praktik Hari 1

Modul ini adalah hasil akhir yang diharapkan dari praktik Hari 1 (H1 Desain Solusi & Arsitektur Modul).
Peserta membuat modulnya sendiri (`takari_spk_albert`, `takari_spk_jocelyn`); modul ini dipakai mentor
sebagai patokan saat review.

Bergantung pada `helpdesk_repair` (Odoo 18 Enterprise).

## ERD

```
helpdesk.team  1 ──< n  helpdesk.ticket (Inquiry)  1 ──< n  repair.order (SPK)  1 ──< n  stock.move (part)
                                                                 │
                                                                 └─ + spk_type (field baru)

res.company 1 ──< n  spk.approver.config (MODEL BARU)  n >── 1  res.users
                         level: review / final
                         team_id → helpdesk.team (latihan A)

res.groups (BARU): Reviewer ⊃ Inventory / User,  Final Approver ⊃ Reviewer
```

Model standar: helpdesk.team, helpdesk.ticket, repair.order, stock.move, res.company, res.users.
Model baru: hanya `spk.approver.config`.

## Tabel gap

| Kebutuhan | Sudah ada di Odoo 18? | Keputusan |
|---|---|---|
| Inquiry punya SPK | Ya: `ticket_id` + tombol Repair (`helpdesk_repair`) | Pakai standar, tampilkan Inquiry di form SPK |
| Part SPK | Ya: `move_ids` | Pakai standar |
| Jenis SPK: inhouse / eksternal / storing / extend | Tidak | Field baru `spk_type` |
| Tanggal jadwal tanpa jam | `schedule_date` (Datetime) | Tipe tetap, tampilan `show_time: false` |
| Inquiry tertutup jika semua SPK selesai | Tidak | Hari 2 |
| Status approval | Tidak | Hari 5 (field terpisah, state standar tetap) |
| Peran Reviewer / Final Approver | Tidak | Group baru dengan `implied_ids` |
| Daftar approver per perusahaan | Tidak | Model baru `spk.approver.config` + rule multi-company |

## Isi modul

| File | Isi | Langkah praktik |
|---|---|---|
| `models/repair_order.py` | `spk_type` (wajib, default Inhouse, tracking) | Bagian 1, langkah 4 |
| `views/repair_order_views.xml` | Inherit form, list, search SPK | Bagian 1, langkah 5 |
| `security/security.xml` | Kategori, group Reviewer & Final Approver, rule multi-company | Bagian 2, langkah 1 dan 4 |
| `models/spk_approver_config.py` | Model approver, unique, constraint user–company, `team_id` check_company | Bagian 2, langkah 2 + latihan A |
| `security/ir.model.access.csv` | Inventory User baca, Inventory Admin penuh | Bagian 2, langkah 3 |
| `views/spk_approver_config_views.xml` | List, form, search, menu Repairs › Configuration › SPK Approvers | Bagian 2, langkah 2 |
| `data/ir_actions_server_data.xml` | Server action **Cek Akses Hari 1** (pengganti test otomatis) | Bagian 2, langkah 6 |

## Matriks akses yang diharapkan

| User | Lihat approver perusahaan sendiri | Lihat approver perusahaan lain | Buat / ubah approver | Menu SPK Approvers |
|---|---|---|---|---|
| Service A (Inventory User, perusahaan utama) | Ya | Tidak | Tidak (AccessError) | Tidak tampil |
| Service B (Inventory User, Takari B) | Ya | Tidak | Tidak (AccessError) | Tidak tampil |
| Reviewer | Ya | Tidak | Tidak | Tidak tampil |
| Final Approver | Ya | Tidak | Tidak | Tidak tampil |
| Inventory Administrator | Ya | Hanya jika perusahaan itu dicentang | Ya | Tampil |

## Cara install

```bash
./odoo-bin -d h1_kunci --addons-path=addons,../enterprise,~/training_addons -i takari_spk_kunci
```

## Cara cek tanpa test: server action Cek Akses Hari 1

1. Login sebagai user yang mau dicek (bukan admin).
2. Buka **Repairs › Orders**, centang satu SPK (atau buka form SPK).
3. Klik **Action** (ikon gear) › **Cek Akses Hari 1**.
4. Muncul dialog berisi: group user, hak baca/buat/ubah approver, jumlah approver dan SPK yang terlihat, dan jumlah SPK per jenis.
   Dialognya berbentuk pesan error supaya mudah dibaca; tidak ada data yang diubah.

Hasil yang diharapkan:

| User | Inventory User | Reviewer | Final Approver | Boleh buat approver | Approver terlihat dari perusahaan |
|---|---|---|---|---|---|
| Service A | True | False | False | False | perusahaan utama saja |
| Service B | True | False | False | False | Takari B saja |
| Reviewer | True | True | False | False | perusahaannya sendiri |
| Final Approver | True | True | True | False | perusahaannya sendiri |
| Inventory Administrator | True | False | False | True | perusahaan yang dicentang |

Cek tambahan secara manual:

- Buat approver yang sama dua kali (sebagai Inventory Administrator) → ditolak.
- Pilih approver yang tidak punya akses ke perusahaan itu → ditolak ("has no access to company").
- Latihan A: pilih tim Helpdesk milik Takari B di approver perusahaan utama → ditolak.

Peserta yang memakai nama modul sendiri cukup mengganti `takari_spk_kunci` di kode server action
dengan nama modulnya, atau membuat server action yang sama lewat **Settings › Technical › Server Actions**.
