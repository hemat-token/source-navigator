# Batasan analisis

Tingkat `HIGH`/`MEDIUM` adalah label heuristik, bukan probabilitas terukur dan bukan jaminan.

Tidak terdeteksi:
- Operator yang bukan operand pertama dalam ekspresinya (`a + b + c`: hanya `+` pertama), operand kiri yang kompleks, `==`/`equals`, `getValue`/`setValue`/`iterator`, `componentN` pada `for ((a, b) in ...)`.
- Infix yang operand kirinya hasil infix/operator lain (`a shl 2 and 1`): sengaja dilewati karena presedensi.
- Dependency antar-module Gradle, source generated, library eksternal.
- Refleksi dan pemakaian dari XML/manifest/Java.

Tipe yang disimpulkan (confidence `MEDIUM`): `it` dan parameter lambda untuk fungsi koleksi umum, `let/also/use/takeIf/apply/run/with`, variabel `for (x in koleksi)`, inisialisasi `a ?: b`, `x as T`, `.apply { }`, `(x as T).m()`, smart cast dari `x is T` di scope yang sama (flow-insensitive), hasil `toLong()/toInt()/toString()`, fungsi project dengan parameter berjenis fungsi, `listOf`/`mutableListOf`/`setOf`, generic class dengan satu level type argument, `fun <T> f(x: T): T` dari argumen sederhana.

Nilai library: rantai yang kepalanya tidak dideklarasikan di mana pun di project (`System.nanoTime()`, `ByteBuffer.allocate(..)`) atau yang melewati tipe library tanpa type argument project dilaporkan `EXTERNAL`, bukan `AMBIGUOUS`. Asumsinya: nilai dari library tidak bertipe project. Asumsi ini bisa salah bila project meng-extend atau men-subclass tipe library melalui Java yang tidak dianalisis.

Sering menjadi `AMBIGUOUS` atau tidak terikat:
- Tipe `Map<K,V>`, generic bersarang, smart cast, tipe `if`/`when`/elvis, delegasi property.
- Hasil fungsi library lain (`remember`, `await`, dll.).
- Overload yang hanya berbeda pada tipe argumen yang tidak bisa disimpulkan.

Penyederhanaan lain:
- Visibility hanya memperhitungkan `private` top-level.
- Variabel lokal dan parameter dipakai untuk scope, tetapi tidak dilaporkan.
- Parser tidak memvalidasi seluruh grammar Kotlin. File dengan kurung/string/komentar tidak seimbang ditolak; konstruksi lain yang tidak dikenali bisa membuat referensi terlewat tanpa peringatan.
- `NOT_FOUND` sering berarti panggilan library yang namanya sama dengan deklarasi di project.
- Seluruh model simbol berada di memori. Pada Okio (±400 file) cache hanya menghemat sekitar 15% waktu karena resolver dan penyalinan lebih dominan daripada parsing.
- Diverifikasi di Linux saja. Windows dan macOS hanya tercakup workflow CI (`.github/workflows/tests.yml`) yang belum pernah dijalankan.

Efek pada salinan: nomor baris bergeser (stack trace berbeda dari source asli), linter mungkin mengeluhkan komentar, permission folder/xattr tidak dijamin ikut tersalin. Symlink absolut atau keluar source tidak disalin dan dicatat di laporan.
