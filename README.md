# Al-Nuur — Platform Islam Digital

Aplikasi web satu file (`al-nuur-islamic-platform.html`, tanpa build step, tanpa dependensi).
Buka langsung di browser atau host statis apa pun.

## Fitur

- **Al-Quran**: 114 surah, teks Utsmani, tajwid berwarna, terjemah Indonesia, transliterasi latin, tafsir, audio per ayat (4 qari), pencarian surah.
- **Jadwal sholat**: berbasis lokasi (geolocation, fallback Jakarta), hitungan mundur ke waktu sholat berikutnya, imsakiyah Ramadan per kota.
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

Perhitungan zakat dan waris bersifat perkiraan untuk membantu, bukan pengganti konsultasi dengan
ulama atau Pengadilan Agama.
