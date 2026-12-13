# pablobarbershop.com: popup Promotion

Laman ini dihoskan di Netlify (site `pablo-barbershop`, id `fec4b1c2-ef33-45a4-ba90-a67d0a8a4192`) dan dideploy secara manual melalui API (tiada repo git).

- `index.html`: salinan index yang sedang live (dengan popup).
- `index.original.html`: salinan sebelum popup ditambah (untuk rollback).
- `promo/promo.json`: **satu-satunya fail yang perlu diubah untuk tukar popup.**
- `promo/snippet.html`: kod popup yang ditampal menggantikan butang Promotion asal.

## promo.json
| Medan | Maksud |
|---|---|
| `aktif` | `true` tunjuk popup, `false` butang terus ke `butang_link` |
| `tamat` | `YYYY-MM-DD` (waktu Malaysia). Selepas tarikh ini popup tak keluar lagi |
| `video` | MP4 bergerak (kosongkan `""` untuk guna gambar sahaja) |
| `gambar` | JPG/PNG (poster untuk video, atau gambar utama) |
| `teks_alt` | penerangan gambar |
| `butang_teks`, `butang_link` | butang di bawah popup |

Fail media mesti dihoskan di domain sendiri (CSP `img-src 'self'`), jadi letak dalam `/promo/`.

## Deploy
Netlify digest deploy: ambil senarai fail deploy semasa (`GET /deploys/{id}/files`), gantikan sha untuk fail yang berubah, `POST /sites/{site}/deploys`, kemudian `PUT` fail-fail yang `required`. Fail lain kekal.
Pautan terus ke popup: https://pablobarbershop.com/#promo
