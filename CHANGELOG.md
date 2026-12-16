# Changelog

## 0.1.1 - 2026-12-16
- Inferensi: variabel `for`, `use/takeIf`, `?:`, `as`, `.apply { }`, smart cast `is`, hasil `toLong()` dkk., argumen berupa rantai ekspresi.
- Nilai library (kepala rantai tidak dideklarasikan di project) dilaporkan `EXTERNAL`, bukan `AMBIGUOUS`.
- Anggota `Int/Long/Byte` bawaan Kotlin menang atas extension project kecuali tipe argumen cocok persis.
- `this` di dalam lambda ber-receiver tidak lagi dianggap class pemilik.

## 0.1.0 - 2026-12-16
- Parser dan resolver Kotlin/KMP, anotasi dua arah, laporan Markdown/JSON, manifest.
- Backup bernomor, transaksi dengan rollback, validasi integritas SHA-256, penanganan SIGTERM.
- Relasi infix dan operator, inferensi tipe lambda/`it`/generic, penanganan typealias dan expect/actual.
- Cache parsing tervalidasi (`--no-cache`, `--cache-dir`).
- Workflow CI untuk Linux, macOS, Windows.
