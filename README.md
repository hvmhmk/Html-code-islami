# Al-Nuur — Platform Islam Digital

Aplikasi web satu file (`al-nuur-islamic-platform.html`, tanpa build step, tanpa dependensi).
Buka langsung di browser atau host statis apa pun.

## Fitur

- **Al-Quran**: 114 surah, teks Utsmani, tajwid berwarna, terjemah Indonesia, transliterasi latin, tafsir, audio per ayat (4 qari), pencarian surah.
- **Tema terang & gelap**: tombol di header, mengikuti preferensi sistem saat pertama dibuka, pilihan tersimpan di perangkat.
- **Bisa dipasang (PWA)**: `manifest.webmanifest` + service worker. Bisa di-install ke home screen dan tetap terbuka saat offline; surah, jadwal, dan beranda yang pernah dibuka ikut tersimpan.
- **Lanjutkan bacaan**: posisi ayat terakhir disimpan dan ditawarkan lagi lewat kartu di beranda.
- **Header ringkas**: 12 halaman dikelompokkan per kategori — Beranda, Al-Quran, **Ibadah** (Sholat, Qiblat, Doa, Dzikir, Asmaul Husna), **Ilmu** (Hadis, Kalender, Konversi), **Muamalah** (Zakat, Waris). Di layar kecil menjadi menu ☰.
- **Jadwal sholat**: mengikuti **GPS perangkat** (nama tempat via reverse-geocode), bisa diganti manual lewat daftar 88 kota Indonesia; lokasi tersimpan untuk kunjungan berikutnya.
  - **Pilihan metode hisab**: Kemenag RI (default), MWL, Umm al-Qura, ISNA, Egyptian, JAKIM, Karachi.
  - **Koreksi ihtiyati** −15…+15 menit per waktu sholat agar cocok dengan jadwal masjid setempat.
  - **Pengingat adzan** lewat notifikasi browser saat waktu sholat masuk.
  - **Jadwal sebulan penuh** lengkap dengan penanda hari ini.
  - **Mode offline**: jadwal yang sudah dimuat disimpan di perangkat dan dipakai lagi saat sinyal hilang.
- **Qiblat**: bearing + jarak ke Ka'bah, jarum mengikuti kompas perangkat bila tersedia.
- **Kalender Hijriyah**: grid Masehi + Hijriyah (Umm al-Qura), hari besar Islam, sejarah Islam. Ada **koreksi −2…+2 hari** agar cocok dengan keputusan sidang isbat; koreksi yang sama dipakai di konversi tanggal dan imsakiyah.
- **Hadis**: Bukhari, Muslim, Abu Dawud, Tirmidzi, Nasai, Ibnu Majah — teks Arab + terjemah Indonesia, paginasi, cari nomor, acak.
- **Doa harian, Asmaul Husna (99), dzikir/tasbih** (dengan target, ronde, tersimpan di perangkat).
- **Kalkulator**: zakat mal, zakat fitrah, zakat profesi, waris faraidh (fraksi eksak, aul, radd, ashabah).
- **Konversi tanggal** Masehi ⇄ Hijriyah, pencarian global (Ctrl/⌘+K), bookmark ayat.

## Berkas

| Berkas | Isi |
| --- | --- |
| `index.html` | Seluruh aplikasi (HTML + CSS + JS, tanpa build step) |
| `manifest.webmanifest` | Metadata PWA: nama, ikon, shortcut |
| `sw.js` | Service worker: cache app shell, network-first untuk navigasi & API |
| `icon-*.png`, `apple-touch-icon.png`, `favicon.png` | Ikon, dibuat oleh `tools/make_icons.py` |
| `al-nuur-islamic-platform.html` | Pengalih ke `index.html` |

## Sumber data

| Data | Sumber |
| --- | --- |
| Teks Quran, terjemah, transliterasi | `api.alquran.cloud` |
| Tajwid berwarna | `api.quran.com` (`uthmani_tajweed`) |
| Tafsir | `equran.id` |
| Jadwal sholat & imsakiyah | `api.aladhan.com` (default method 20 — Kemenag RI, bisa diganti di Pengaturan) |
| Hadis | `hadis-api-id.vercel.app` |
| Audio tilawah | `cdn.islamic.network` |
| Kalender Hijriyah | `Intl` `islamic-umalqura` (Umm al-Qura) |

## Menjalankan

### Lokal

```bash
git clone https://github.com/hvmhmk/Html-code-islami.git
cd Html-code-islami
python3 -m http.server 8000
```

Buka `http://localhost:8000/`.

Jangan buka lewat `file://` (klik dua kali): browser memblokir geolocation di sana sehingga jadwal
sholat terkunci ke Jakarta dan clipboard dibatasi. Lewat `http://localhost` semuanya berjalan normal.

### GitHub Pages

Situs ini statis, tanpa build step. Deploy otomatis lewat GitHub Actions (`.github/workflows/pages.yml`):

1. **Settings → Pages → Build and deployment → Source: GitHub Actions** (sekali saja).
2. Push ke `main`, atau jalankan workflow **Deploy ke GitHub Pages** secara manual dari tab Actions.
3. URL: `https://hvmhmk.github.io/Html-code-islami/`

Catatan: GitHub Pages untuk repo **private** memerlukan plan Pro/Team/Enterprise. Untuk akun Free,
repo harus dijadikan public lebih dulu. `al-nuur-islamic-platform.html` tetap tersedia dan otomatis
mengalihkan ke `index.html`.

Service worker hanya aktif di `https://` atau `localhost`. Setelah perubahan `sw.js`, versi cache perlu
dinaikkan (`const VERSION` di `sw.js`) supaya pengguna lama mendapat app shell terbaru.

Perhitungan zakat dan waris bersifat perkiraan untuk membantu, bukan pengganti konsultasi dengan
ulama atau Pengadilan Agama.
