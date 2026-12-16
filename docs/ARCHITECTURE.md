# Arsitektur

| Paket | Tanggung jawab |
|---|---|
| `scanner` | snapshot + hash, penyalinan, filter analisis, aturan symlink |
| `parsers` | kontrak `LanguageParser`, registry, parser Kotlin |
| `analyzer` | model simbol/scope, resolver, jenis relasi, confidence |
| `annotator` | format blok, sisip/hapus baris, validasi |
| `output` | pipeline, backup, transaksi, laporan |

Parser Kotlin: `lexer` (token, string template, komentar bersarang), `declarations` (deklarasi dan scope), `references` (tipe, receiver, argumen), `parser` (statement dan block). Parser ini struktural, bukan parser grammar lengkap.

Keputusan penting:
- **Hanya menyisipkan baris utuh.** Byte asli tidak pernah diedit; BOM dan CRLF dipertahankan. Titik sisip digeser ke atas jika berada di dalam string/komentar multiline, KDoc, atau header deklarasi beranotasi.
- **ID simbol** = hash nama lengkap, jenis, receiver, tipe parameter (ditambah file bila ada duplikat), bukan nomor baris.
- **Analisis membaca salinan**, sehingga hasil konsisten dengan yang dipasang.
- **Cache** (`utils/cache.py`): model hasil parse disimpan per file, kunci = hash isi + hash kode `parsers/`/`analyzer/` + bahasa. Hanya dibaca dari folder milik user tanpa akses grup/other (pickle). Resolusi selalu dihitung ulang, jadi hasil cache identik dengan tanpa cache.
- **Inferensi** (`analyzer/inference.py`): tipe `it`, parameter lambda, generic, dan fungsi stdlib umum; selalu berlabel `MEDIUM`.
- Blok `[sn]` lama dibuang sebelum parsing, sehingga hasil idempoten.
