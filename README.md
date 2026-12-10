# Al-Nuur — Platform Islam Digital

Aplikasi web satu file (`al-nuur-islamic-platform.html`, tanpa build step, tanpa dependensi).
Buka langsung di browser atau host statis apa pun.

## Fitur

- **Al-Quran**: 114 surah, teks Utsmani, tajwid berwarna, terjemah Indonesia, transliterasi latin, tafsir, audio per ayat (4 qari), pencarian surah.
- **Jadwal sholat**: mengikuti **GPS perangkat** (nama tempat via reverse-geocode), bisa diganti manual lewat daftar 88 kota Indonesia; lokasi tersimpan untuk kunjungan berikutnya. Hitungan mundur ke waktu sholat berikutnya + imsakiyah Ramadan yang ikut lokasi.
- **Qiblat**: bearing + jarak ke Ka'bah, jarum mengikuti kompas perangkat bila tersedia.
- **Kalender Hijriyah**: grid Masehi + Hijriyah (Umm al-Qura), hari besar Islam, sejarah Islam.
- **Hadis**: Bukhari, Muslim, Abu Dawud, Tirmidzi, Nasai, Ibnu Majah — teks Arab + terjemah Indonesia, paginasi, cari nomor, acak.
- **Doa harian, Asmaul Husna (99), dzikir/tasbih** (dengan target, ronde, tersimpan di perangkat).
- **Kalkulator**: zakat mal, zakat fitrah, zakat profesi, waris faraidh (fraksi eksak, aul, radd, ashabah).
- **Konversi tanggal** Masehi ⇄ Hijriyah, pencarian global (Ctrl/⌘+K), bookmark ayat.

## Sumber data

| Data | Sumber |
| --- | --- |
| Teks Quran, terjemah, transliterasi | `api.alquran.cloud` |
| Tajwid berwarna | `api.quran.com` (`uthmani_tajweed`) |
| Tafsir | `equran.id` |
| Jadwal sholat & imsakiyah | `api.aladhan.com` (method 11 — Kemenag RI) |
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

Perhitungan zakat dan waris bersifat perkiraan untuk membantu, bukan pengganti konsultasi dengan
ulama atau Pengadilan Agama.
