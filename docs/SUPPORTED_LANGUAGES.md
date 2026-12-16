# Bahasa yang didukung

| Bahasa | Status |
|---|---|
| Kotlin / KMP (`.kt`, `.kts`) | didukung dengan batasan (lihat ANALYSIS_LIMITATIONS.md) |
| Lainnya | belum didukung |

Menambah bahasa: implementasikan `parsers/base.py::LanguageParser` (`parse`, `lex`, `resolve`, `line_comment`, `extensions`), daftarkan di `registry.py`, tambahkan pilihan `--language`, fixture, test, dan dokumentasi batasan. Model simbol dan jenis relasi saat ini masih berorientasi Kotlin/JVM; bahasa yang sangat berbeda mungkin memerlukan perluasan.
