# Source Navigator

Offline, two-way navigation comments for Kotlin / Kotlin Multiplatform. No AI, no API, no network.

[![CI](https://github.com/hemat-token/source-navigator/actions/workflows/ci.yml/badge.svg)](https://github.com/hemat-token/source-navigator/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/source-navigator)](https://pypi.org/project/source-navigator/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

**Ecosystem:** [projdoc](https://github.com/hemat-token/projdoc) · [runbook-tool](https://github.com/hemat-token/runbook-tool) · [reposkel](https://github.com/hemat-token/reposkel) — *4 tools that dogfood each other in CI*

Source Navigator menyalin project Anda, lalu menambahkan komentar di **deklarasi** (dipakai di mana) dan di **lokasi pemakaian** (dideklarasikan di mana). Berguna saat membaca codebase tanpa IDE, saat review, atau saat membagikan source sebagai teks.

## Masalah yang diselesaikan
Membaca codebase Kotlin sebagai teks (diff, review, dibagikan ke orang atau alat lain) tidak memberi tahu siapa memakai fungsi ini atau fungsi itu dideklarasikan di mana. Source Navigator menuliskan jawabannya langsung ke dalam salinan source, sepenuhnya offline dan deterministik.

## Fitur
- Deklarasi: class (semua varian), interface, object, companion, enum entry, constructor, property, constant, typealias, function, extension.
- Relasi: call, constructor, type reference, inheritance, implementation, override, property read/write, extension, function reference, annotation, delegation, infix, operator (`+ - * / % [] in invoke componentN compareTo`), import (hanya di laporan).
- Resolusi: package, import/alias/star, scope, nested & companion, overload (jumlah, nama, tipe argumen, rantai ekspresi), typealias, receiver yang tipenya diketahui atau disimpulkan (`it`, parameter lambda, variabel `for`, `apply/run/with/let/use`, `listOf(...)`, `a ?: b`, `x as T`, smart cast `x is T`, generic class `Repo<User>`), expect/actual.
- Cache parsing yang divalidasi (hash file + hash kode parser).
- Tidak pasti = `AMBIGUOUS`; tidak pernah ditebak.
- Source asli tidak disentuh; output lama di-rename menjadi backup.
- Laporan Markdown, JSON, dan manifest SHA-256.

## Instalasi
Python 3.9+ (diuji pada 3.12), tanpa dependency.

```bash
pip install .
source-navigator /path/project
# atau tanpa instalasi:
python -m source_navigator /path/project
```

## Sebelum
```kotlin
fun authenticate(user: String) = user.isNotEmpty()

fun main() {
    authenticate("ana")
}
```

## Sesudah
```kotlin
// SOURCE NAVIGATION [sn]
// ID: sym_eb17fc84abf6
// TYPE: FUNCTION
// NAME: authenticate
// REFERENCED BY:
//   - Login.kt:4 [CALL]
// CONFIDENCE: HIGH
// END SOURCE NAVIGATION [sn]
fun authenticate(user: String) = user.isNotEmpty()

// SOURCE NAVIGATION [sn]
// ID: sym_46d38946ddd0
// TYPE: FUNCTION
// NAME: main
// REFERENCED BY: (no resolved references)
// END SOURCE NAVIGATION [sn]
fun main() {
    // SOURCE NAVIGATION [sn]
    // TARGET: Login.kt:1
    // SYMBOL: authenticate
    // TYPE: FUNCTION
    // RELATION: CALL
    // CONFIDENCE: HIGH
    // END SOURCE NAVIGATION [sn]
    authenticate("ana")
}
```
Nomor baris di komentar selalu mengacu pada source **asli**.

## CLI
| Opsi | Arti |
|---|---|
| `--output PATH` | default `<source>_annotated` |
| `--dry-run` | analisis dan tampilkan rencana, tanpa menulis |
| `--report-only` | output hanya berisi laporan |
| `--no-annotations` | salinan utuh + laporan, tanpa komentar |
| `--force` | izinkan mengganti folder output yang bukan buatan alat ini (tetap di-backup) |
| `--language kotlin` | satu-satunya bahasa saat ini |
| `--exclude PATTERN` | jangan dianalisis (tetap disalin); boleh diulang |
| `--include-hidden` | analisis file tersembunyi |
| `--no-cache`, `--cache-dir PATH` | cache parsing (default `~/.cache/source-navigator`, hanya dipakai bila folder hanya dapat diakses pemilik) |
| `--verbose`, `--quiet`, `--version` | |

`build/`, `out/`, `node_modules/`, `__pycache__/` disalin tetapi tidak dianalisis.

Exit code: 0 sukses, 1 umum/dibatalkan, 2 argumen atau path ditolak, 3 analisis gagal, 4 integritas gagal, 5 operasi file/transaksi gagal.

## Cara kerja
snapshot SHA-256 → salin ke folder sementara → lex & parse → resolve → sisipkan komentar → validasi (hapus komentar harus menghasilkan byte asli) → cek source tidak berubah → laporan → rename.

## Backup dan recovery
Output lama menjadi `NAMA-bak`, lalu `NAMA-bak-2`, dan seterusnya; tidak pernah dihapus otomatis. Jika proses dimatikan paksa (SIGKILL, listrik padam) tepat di antara dua rename, rename folder backup terbaru kembali ke nama semula. Folder `.NAMA.tmp-*` yang tertinggal aman dihapus.

## Batasan
Baca [docs/ANALYSIS_LIMITATIONS.md](docs/ANALYSIS_LIMITATIONS.md). Ini analisis heuristik, bukan compiler: daftar referensi bisa tidak lengkap.

## Testing
```bash
pip install -e ".[dev]" && pytest
```

## Dokumentasi
[Arsitektur](docs/ARCHITECTURE.md) · [Bahasa](docs/SUPPORTED_LANGUAGES.md) · [Pengembangan](docs/DEVELOPMENT.md) · [Kontribusi](CONTRIBUTING.md)

## Roadmap
Inferensi tipe yang lebih dalam (`Map<K,V>`, smart cast, tipe `if`/`when`/elvis), `getValue`/`iterator`, lalu Java, Python, JavaScript/TypeScript, Go, Rust, C/C++, PHP.

## Ecosystem Integrations (Dogfooding)
Project ini **dibangun saling pakai** dengan 3 tools saudara — lihat CI [`.github/workflows/ci.yml`](.github/workflows/ci.yml):

| Tool | Peran di CI source-navigator |
|------|------------------------------|
| **[projdoc](https://github.com/hemat-token/projdoc)** | Generate `STRUCTURE.md` untuk project ini (lihat artifact `structure-md`) |
| **[runbook-tool](https://github.com/hemat-token/runbook-tool)** | Analisis log `pytest` sendiri → hasil `ai-task.md` (lihat artifact `runbook-self`) |
| **[reposkel](https://github.com/hemat-token/reposkel)** | Template CI ini di-generate via reposkel `--type python` |

> Artifact CI bisa di-download dari run workflow: `structure-md`, `runbook-self`.

## Lisensi
MIT.
