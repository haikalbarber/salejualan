# Cara pasang popup Promosi OKU di pablobarbershop.com

1. Salin `promo-oku.mp4` dan `promo-oku.jpg` ke folder website (sama tempat dengan `index.html`).
2. Dalam `index.html`, cari baris ini (bawah `</header>`):
   `<div class="promo"><a class="promo-btn" href="https://l.fresha.com/1nnc2b147" target="_blank" rel="noopener"><span class="fire" aria-hidden="true">🔥</span>Promotion</a></div>`
3. Gantikan baris itu dengan SEMUA isi `promo-popup-snippet.html`.
4. Deploy ke Netlify seperti biasa.

Hasil: tekan 🔥 Promotion → popup poster OKU (bergerak) + butang "Book di Fresha".
Pautan terus ke popup: https://pablobarbershop.com/#promo
Bila promosi tamat (selepas 31 Dis 2026), pulihkan baris asal di langkah 2.
