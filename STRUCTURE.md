# source-navigator — Struktur File & Penjelasan Logika

> Dihasilkan otomatis oleh `projdoc.py` v1.2 pada 2026-12-16 10:35. Jangan edit manual: isi deskripsi lewat `STRUCTURE.notes.json` lalu generate ulang.

---

## 1. Ringkasan

- **Total:** 62 file (0 aset/biner)
- **Bahasa/jenis:** Python 45 file/3856 baris, Markdown 7 file/202 baris, Kotlin 5 file/159 baris, YAML 1 file/18 baris, TOML 1 file/26 baris, Teks 1 file/3 baris
- **Entry point:** `examples/after/Login.kt` → main (L17), `examples/before/Login.kt` → main (L3), `source_navigator/cli.py` → __main__ (L103), `tests/fixtures/shop/src/com/shop/ui/Screen.kt` → main (L43)
- **Deskripsi:** 0 manual (notes) + 20 dari komentar kode, dari 50 file kode

### Pohon direktori

```
source-navigator/  (7 file di root)
├── .github/workflows/  (1 file)
├── docs/  (4 file)
├── examples/  (2 file)
│   ├── after/  (1 file)
│   └── before/  (1 file)
├── source_navigator/  (37 file)
│   ├── analyzer/  (7 file)
│   ├── annotator/  (4 file)
│   ├── output/  (5 file)
│   ├── parsers/  (8 file)
│   │   └── kotlin/  (5 file)
│   ├── scanner/  (4 file)
│   └── utils/  (5 file)
└── tests/  (11 file)
    └── fixtures/shop/src/com/shop/  (3 file)
        ├── data/  (1 file)
        ├── model/  (1 file)
        └── ui/  (1 file)
```

## 2. Build & dependensi

_Tidak ditemukan file build/dependensi yang dikenal._

## 3. Route

### 3.1 Route navigasi internal (aplikasi)

_Tidak ada route navigasi terdeteksi._

### 3.2 Route server / HTTP (yang didefinisikan project ini)

_Tidak ada route server terdeteksi._

## 4. API & endpoint yang dipakai

_Tidak ada panggilan API/URL terdeteksi._

## 5. Struktur file & deklarasi

Format deklarasi mencakup class, interface, object, enum, data model, typealias, function/method, property/field, dan konstanta. `·` = anggota container di atasnya; nilai yang terindikasi rahasia disensor sebagai `***`.

### 5.1 `.github`

#### `workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `tests.yml`<br><sub>18 baris</sub> | — |

### 5.2 `docs`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `ANALYSIS_LIMITATIONS.md`<br><sub>29 baris</sub> | Batasan analisis |
| `ARCHITECTURE.md`<br><sub>20 baris</sub> | Arsitektur |
| `DEVELOPMENT.md`<br><sub>13 baris</sub> | Pengembangan |
| `SUPPORTED_LANGUAGES.md`<br><sub>9 baris</sub> | Bahasa yang didukung |

### 5.3 `examples`

#### `after/`

| File | Fungsi / deklarasi |
|---|---|
| `Login.kt`<br><sub>27 baris</sub> | SOURCE NAVIGATION sn<br>`fun authenticate(user: String)` — SOURCE NAVIGATION sn ID: sym_eb17fc84abf6 TYPE: FUNCTION NAME: authenticate REFERENCED BY…<br>`fun main()` — SOURCE NAVIGATION sn ID: sym_46d38946ddd0 TYPE: FUNCTION NAME: main REFERENCED BY: (no re… |

#### `before/`

| File | Fungsi / deklarasi |
|---|---|
| `Login.kt`<br><sub>6 baris</sub> | `fun authenticate(user: String)`<br>`fun main()` |

### 5.4 `source_navigator`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>3 baris</sub> | Source Navigator: local, two-way source code navigation comments. |
| `__main__.py`<br><sub>5 baris</sub> | — |
| `cli.py`<br><sub>105 baris</sub> | CLI: --output, --dry-run, --report-only, --no-annotations, --force, --language, --exclude, --no-cache, --cache-dir, --include-hidden, --verbose, --quiet, --version<br>`def build_parser()`<br>`def plan_text(config)`<br>`def main(argv=None)`<br><sub>+1 private/preview/lokal disembunyikan</sub> |
| `config.py`<br><sub>49 baris</sub> | `REPORT_MD = 'SOURCE_NAVIGATION_REPORT.md'`<br>`REPORT_JSON = 'SOURCE_NAVIGATION_REPORT.json'`<br>`MANIFEST = 'SOURCE_NAVIGATION_MANIFEST.json'`<br>`REPORT_FILES = (REPORT_MD, REPORT_JSON, MANIFEST)`<br>`TOOL_ID = 'source-navigator'`<br>`DEFAULT_ANALYSIS_EXCLUDES = ('build', 'out', 'node_modules', '__pycache__')`<br>`class NavigatorError(Exception)`<br>`class UsageError(NavigatorError)`<br>`class AnalysisError(NavigatorError)`<br>`class IntegrityError(NavigatorError)`<br>`class TransactionError(NavigatorError)`<br>`@dataclass class Config {source: Path, output: Path, language: str, excludes: list, include_hidden: bool, annotate: bool, report_only: bool, dry…}`<br>· `source: Path`<br>· `output: Path`<br>· `language: str = 'kotlin'`<br>· `excludes: list = field(default_factory=list)`<br>· `include_hidden: bool = False`<br>· `annotate: bool = True`<br>· `report_only: bool = False`<br>· `dry_run: bool = False`<br>· `force: bool = False`<br>· `use_cache: bool = True`<br>· `cache_dir: Path = None` |

#### `analyzer/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | analyzer package. |
| `confidence.py`<br><sub>7 baris</sub> | `ORDER = {HIGH: 0, MEDIUM: 1}`<br>`def lowest(*levels)` |
| `inference.py`<br><sub>131 baris</sub> | Types that are not written down: lambda parameters, generics, common stdlib calls.<br>`SEQUENCES = ('List', 'MutableList', 'Set', 'MutableSet', 'Collection', 'Iterable'…`<br>`FACTORIES = {'listOf': 'List', 'mutableListOf': 'MutableList', 'setOf': 'Set', 'm…`<br>`SCOPE_FUNCTIONS = ('let', 'also', 'use', 'takeIf', 'takeUnless')`<br>`RETURNS_RECEIVER = ('apply', 'also', 'takeIf', 'takeUnless', 'onEach')`<br>`CONVERSIONS = {'toLong': 'Long', 'toInt': 'Int', 'toShort': 'Short', 'toByte': 'Byt…`<br>`EXTERNAL = '<external>'`<br>`NONE = (None, [], [])`<br>`class InferenceMixin`<br>· `def probe(symbol, chain)`<br>· `def expand_alias(kind)`<br>· `def named_type(name, scope, file, arguments=())`<br>· `def element_of(kind, scope, file)`<br>· `def stdlib_member(kind, name, ref)` — Result of a standard-library call on 'kind' (project members are checked first).<br>· `def factory(name, ref, after)` — listOf(User(...)) or listOf<User>().<br>· `def substitute(member, owner_kind, result, ref)` — Replace a class type parameter (T) by the receiver's type argument.<br>· `def lambda_parameter(symbol)` — Type of 'it' or of an untyped lambda parameter.<br>· `def generic_result(function, ref)` — 'fun <T> identity(value: T): T' called with a value of a known type. |
| `relationships.py`<br><sub>47 baris</sub> | `@dataclass(eq=False) class Relationship {file: str, line: int, pos: int, target: object, relation: str, confidence: str}`<br>· `file: str`<br>· `line: int`<br>· `pos: int`<br>· `target: object`<br>· `relation: str`<br>· `confidence: str`<br>`@dataclass(eq=False) class Unresolved {file: str, line: int, name: str, status: str, reason: str, candidates: list}`<br>· `file: str`<br>· `line: int`<br>· `name: str`<br>· `status: str`<br>· `reason: str = ''`<br>· `candidates: list = field(default_factory=list)`<br>`def relation_for(ref, target)` |
| `resolver.py`<br><sub>603 baris</sub> | Binds references to declarations.<br>`LITERALS = ('String', 'Char', 'Int', 'Long', 'Float', 'Double', 'Boolean')`<br>`INTEGRAL = ('Int', 'Long', 'Short', 'Byte')`<br>`IGNORED_NAMES = ('it', 'field', '_')`<br>`def module_of(path)`<br>`def source_set_of(path)`<br>`class Resolver(InferenceMixin)`<br>· `def __init__(models)`<br>· `def supertypes_of(cls, seen=None)` — Project supertypes of a class symbol, nearest first, plus 'has external parent'.<br>· `def member_levels(cls, name, static=False)` — Candidates per inheritance level; the nearest non-empty level wins.<br>· `def visible_top(package, name, file)`<br>· `def package_levels(name, file)` — (candidates, confidence, is_explicit_import) in Kotlin priority order.<br>· `def lookup_type(name, scope, file)`<br>· `def prefer(candidates, file)` — Collapse expect/actual pairs and per-module duplicates, one signature at a time.<br>· `def lookup_name(name, ref)` — Unqualified name: yields (candidates, confidence) from innermost outwards.<br>· `def matching_extensions(name, type_name, type_symbols, file)`<br>· `def context_receiver(scope, ref)`<br>· `def type_of(symbol, ref=None)` — ((type name, type symbols, type arguments), confidence) of a value or result.<br>· `def resolve_chain(chain, ref)` — (type name, type symbols, is static access, confidence, type arguments).<br>· `def is_external(kind)` — A type that certainly is not declared in the project and carries no project type argument…<br>· `def cast_members(variable, name, ref)` — Members found through 'variable is T' checks in an enclosing scope.<br>· `def resolve_qualified(chain)` — Receiver written as a fully qualified name.<br>· `def expand_callables(candidates)`<br>· `def argument_type(hint, ref)`<br>· `def canonical(name, scope, file, depth=0)` — Follow typealiases to the underlying type name.<br>· `def compatible(actual, expected, candidate, ref, strict=False)` — True, False or None (cannot tell).<br>· `def score(candidate, ref)` — None if not applicable, otherwise the number of exact argument matches.<br>· `def select(candidates, ref, confidence)` — (chosen, confidence, leftovers)<br>· `def run()`<br>· `def invoke_target(candidates, ref)`<br>· `def bind_operator(ref, relationships, unresolved)` — Infix and operator syntax.<br>· `def bind(ref, relationships, unresolved)`<br>· `def imports(model, relationships)`<br>· `def overrides(model, relationships)`<br><sub>+1 private/preview/lokal disembunyikan</sub> |
| `scopes.py`<br><sub>28 baris</sub> | `ORDERED_KINDS = ('function', 'lambda', 'block')`<br>`@dataclass(eq=False) class Scope {kind: str, parent: 'Scope', owner: object, receiver: str, names: dict, type_params: set, fn: str, context: tuple}`<br>· `kind: str`<br>· `parent: 'Scope' = None`<br>· `owner: object = None`<br>· `receiver: str = None`<br>· `names: dict = field(default_factory=dict)`<br>· `type_params: set = field(default_factory=set)`<br>· `fn: str = None`<br>· `context: tuple = None`<br>· `def declare(symbol)`<br>· `def chain()`<br>· `def is_type_param(name)` |
| `symbols.py`<br><sub>81 baris</sub> | `TYPE_KINDS = ('CLASS', 'ABSTRACT_CLASS', 'DATA_CLASS', 'SEALED_CLASS', 'VALUE_CLAS…`<br>`CALLABLE_KINDS = ('FUNCTION', 'EXTENSION_FUNCTION', 'CONSTRUCTOR')`<br>`LOCAL_KINDS = ('PARAMETER', 'LOCAL')`<br>`@dataclass(eq=False) class Param {name: str, type: str, lambda_types: list, has_default: bool, vararg: bool}`<br>· `name: str`<br>· `type: str = None`<br>· `lambda_types: list = None`<br>· `has_default: bool = False`<br>· `vararg: bool = False`<br>`@dataclass(eq=False) class Symbol {name: str, kind: str, file: str, line: int, pos: int, anchor_line: int, scope: object, modifiers: frozenset, body: obje…}`<br>· `name: str`<br>· `kind: str`<br>· `file: str`<br>· `line: int`<br>· `pos: int`<br>· `anchor_line: int`<br>· `scope: object`<br>· `modifiers: frozenset = frozenset()`<br>· `body: object = None`<br>· `params: list = field(default_factory=list)`<br>· `type: str = None`<br>· `init: list = None`<br>· `receiver: str = None`<br>· `type_args: list = field(default_factory=list)`<br>· `type_params: list = field(default_factory=list)`<br>· `context: tuple = None`<br>· `supertypes: list = field(default_factory=list)`<br>· `local: bool = False`<br>· `package: str = ''`<br>· `id: str = ''`<br>· `def qualified()`<br>`@dataclass(eq=False) class Reference {file: str, line: int, pos: int, name: str, relation: str, scope: object, chain: list, args: list}`<br>· `file: str`<br>· `line: int`<br>· `pos: int`<br>· `name: str`<br>· `relation: str`<br>· `scope: object`<br>· `chain: list = None`<br>· `args: list = None`<br>… +13 deklarasi lain |

#### `annotator/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | annotator package. |
| `formatter.py`<br><sub>47 baris</sub> | `BEGIN = 'SOURCE NAVIGATION [sn]'`<br>`END = 'END SOURCE NAVIGATION [sn]'`<br>`MAX_USES = 40`<br>`def declaration_lines(symbol, uses, possible=())`<br>`def reference_lines(rel)`<br>`def block(sections, prefix, indent)`<br><sub>+2 private/preview/lokal disembunyikan</sub> |
| `insertion.py`<br><sub>63 baris</sub> | Whole comment lines are inserted and removed; no existing byte is ever edited.<br>`def strip_navigation(text, parser)` — Remove blocks created earlier.<br>`def safe_line(line, tokens)` — Move an insertion point above multi-line strings/comments and above KDoc.<br>`def insert_navigation(text, sections_by_line, parser)` |
| `validator.py`<br><sub>12 baris</sub> | `def code_tokens(text, parser)`<br>`def validate_annotation(original, annotated, parser)` — Removing our blocks must give the original back, and the code must be unchanged. |

#### `output/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | output package. |
| `backup.py`<br><sub>13 baris</sub> | `def next_backup_path(target: Path) -> Path` — target-bak, then target-bak-2, -bak-3 ... |
| `builder.py`<br><sub>209 baris</sub> | Pipeline: snapshot, copy, parse, resolve, annotate, validate, report, install.<br>`@dataclass class Result {total_files: int, analyzed: list, symbols: list, relationships: list, unresolved: list, failures: dict, skipped: dict,…}`<br>· `total_files: int = 0`<br>· `analyzed: list = field(default_factory=list)`<br>· `symbols: list = field(default_factory=list)`<br>· `relationships: list = field(default_factory=list)`<br>· `unresolved: list = field(default_factory=list)`<br>· `failures: dict = field(default_factory=dict)`<br>· `skipped: dict = field(default_factory=dict)`<br>· `annotated: list = field(default_factory=list)`<br>· `integrity: dict = field(default_factory=dict)`<br>· `backup: object = None`<br>· `cache: dict = field(default_factory=dict)`<br>`def read_text(path)`<br>`def is_generated(directory)`<br>`def scan_source(config)`<br>`def analyze(root, snap, config, parser)`<br>`def plan_annotations(result)` — file -> line of the clean source -> comment sections.<br>`def write_preserving_mode(path, data)`<br>`def annotate(staging, result, parser)`<br>`def verify_copy(staging, snap, annotated)`<br>`def verify_source(config, snap)`<br>`def run(config)` |
| `report.py`<br><sub>104 baris</sub> | `SCHEMA_VERSION = 1`<br>`LIST_LIMIT = 200`<br>`def build_data(result)`<br>`def to_markdown(data)`<br>`def write_reports(directory, result, original_hashes)` |
| `transaction.py`<br><sub>66 baris</sub> | `class Transaction` — Build into a sibling temp directory, then swap it in with renames.<br>· `def __init__(target: Path)`<br>· `def __enter__()`<br>· `def commit()`<br>· `def __exit__(*exc)`<br><sub>+1 private/preview/lokal disembunyikan</sub> |

#### `parsers/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | parsers package. |
| `base.py`<br><sub>25 baris</sub> | Plugin contract for languages.<br>`class ParseError(Exception)`<br>`class LanguageParser(ABC)`<br>· `name: str`<br>· `extensions: tuple`<br>· `line_comment: str`<br>· `@abstractmethod def parse(path: str, text: str)` — Return a FileModel or raise ParseError.<br>· `@abstractmethod def lex(text: str) -> list` — Return tokens with kind, text, line and end_line (comments included).<br>· `@abstractmethod def resolve(models: list)` — Return (list of Relationship, list of Unresolved). |
| `registry.py`<br><sub>9 baris</sub> | `def get_parser(language: str)` |

#### `parsers/kotlin/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | kotlin package. |
| `declarations.py`<br><sub>431 baris</sub> | Declaration parsing: classes, functions, properties, constructors, typealiases.<br>`DECLARATORS = ('class', 'interface', 'object', 'fun', 'val', 'var', 'typealias', 'c…`<br>`CONTINUES_AFTER = ('=', '+', '-', '*', '/', '&&', '\|\|', '?:', '.', '?.', ',', '->', '%')`<br>`CONTINUES_BEFORE = ('.', '?.', '?:', '&&', '\|\|', 'else', 'as')`<br>`class DeclarationMixin`<br>· `def declaration_start(c, i)` — If a declaration starts at i, return (keyword index, modifiers), else None.<br>· `def declare(c, start, keyword, modifiers, scope)`<br>· `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`<br>· `@staticmethod def parameter_names(c, i)`<br>· `def type_parameters(c, i, scope)`<br>· `def declare_type(c, start, keyword, modifiers, scope)`<br>· `def supertype_list(c, i, scope, symbol=None)`<br>· `def anonymous_object(c, keyword, scope)`<br>· `def enum_entries(c, i, close, owner)`<br>· `def parameters(c, opening, scope, properties_in=None)`<br>· `def declare_constructor(c, start, keyword, modifiers, scope)`<br>· `def declare_function(c, start, keyword, modifiers, scope)`<br>· `def receiver_type(c, start, dot, scope)` — Type between 'fun'/'val' and the '.' before the declared name.<br>· `@staticmethod def after_generics(c, i)`<br>· `def expression_end(c, i)`<br>· `def declare_property(c, start, keyword, modifiers, scope)`<br>· `def initializer_chain(c, i)` — Receiver chain for 'a.b.c()' style initializers, used for type inference. |
| `lexer.py`<br><sub>160 baris</sub> | Kotlin tokenizer: comments (nested), strings with templates, raw strings, chars.<br>`PUNCT = ('===', '!==', '..<', '?.', '?:', '::', '->', '..', '==', '!=', '<=',…`<br>`@dataclass class Token {kind: str, text: str, start: int, end: int, line: int, col: int, end_line: int, nl_before: bool, inner: list}`<br>· `kind: str`<br>· `text: str`<br>· `start: int`<br>· `end: int`<br>· `line: int`<br>· `col: int`<br>· `end_line: int`<br>· `nl_before: bool = False`<br>· `inner: list = field(default_factory=list)`<br>`class Lexer`<br>· `def __init__(text: str)`<br>· `def tokens() -> list`<br><sub>+4 private/preview/lokal disembunyikan</sub> |
| `parser.py`<br><sub>219 baris</sub> | · `def __init__(path)`<br>· `def header(c)`<br>· `def walk(c, i, end, scope)` — Walk statements and expressions in c.tokensi:end.<br>· `def lambda_context(c, opening)` — (receiver chain, function name) of the call that takes this lambda.<br>· `def braces(c, opening, scope)`<br>· `def for_loop(c, i, scope)`<br>· `def catch_block(c, i, scope)`<br>· `@staticmethod def is_accessor(c, i, scope)`<br>· `def accessor(c, i, scope)`<br>`class KotlinParser(LanguageParser)`<br>· `def lex(text)`<br>· `def parse(path, text)`<br>· `def resolve(models)`<br><sub>+1 private/preview/lokal disembunyikan</sub> |
| `references.py`<br><sub>380 baris</sub> | Token cursor helpers, type spans, receiver chains, call arguments, expression walking.<br>`ASSIGN = ('=', '+=', '-=', '*=', '/=', '%=')`<br>`OPEN = {'(': ')', '[': ']', '{': '}'}`<br>`class Cursor` — A token list with matched brackets.<br>· `def __init__(tokens, error)`<br>· `def text(i)` — Punctuation or identifier text; '' for literals and out of range.<br>· `def is_name(i)`<br>· `def generic_end(i)` — Index of the '>' closing the type argument list at i, else None.<br>`class ReferenceMixin`<br>· `def add_ref(token, name, relation, scope, chain=None, args=None)`<br>· `def parse_type(c, i, scope, relation='TYPE_REFERENCE')` — Consume a type starting at i.<br>· `def annotation(c, i, scope)` — Consume '@Name(...)' (or '@file:Name'); returns the next index.<br>· `def receiver_chain(c, i)` — Segments left of the '.' preceding token i.<br>· `@staticmethod def cast_in_parentheses(c, opening, close)` — Type name T of '(expression as T)' / '(expression as?<br>· `def type_hint(c, start, end)`<br>· `def simple_chain(c, start, end)` — 'a.b(x).c' covering exactly tokens [start, end) as receiver segments.<br>· `def call_args(c, opening)`<br>· `def name_use(c, i, scope)` — Classify an identifier found in expression position.<br>· `@staticmethod def ends_operand(c, i)`<br>· `def is_infix(c, i)` — 'left name right' on one line.<br>· `@staticmethod def operand_end(c, i)`<br>· `def left_operand(c, i)` — Receiver chain ending right before the operator at i, only when the operator is the first…<br>· `def operator_use(c, i, scope)` — a + b, ai, a in b, -a. Recorded quietly: only project operators are reported.<br>· `@staticmethod def is_header_brace(c, i)` — True in 'for (x in items) {' style positions where '{' is not a trailing lambda. |

#### `scanner/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | scanner package. |
| `discovery.py`<br><sub>10 baris</sub> | `def discover(snap: Snapshot, extensions, analysis_filter: AnalysisFilter) -> list` |
| `filesystem.py`<br><sub>53 baris</sub> | `@dataclass class Snapshot {files: dict, dirs: list, links: dict, skipped: dict}`<br>· `files: dict = field(default_factory=dict)`<br>· `dirs: list = field(default_factory=list)`<br>· `links: dict = field(default_factory=dict)`<br>· `skipped: dict = field(default_factory=dict)`<br>`def take_snapshot(root: Path) -> Snapshot` — Walk the tree without following symlinks and hash every regular file.<br>`def copy_snapshot(source: Path, dest: Path, snap: Snapshot) -> None` |
| `ignore.py`<br><sub>26 baris</sub> | `class AnalysisFilter` — Decides which files are analyzed.<br>· `def __init__(patterns=(), include_hidden=False)`<br>· `def is_excluded(rel: str) -> bool` |

#### `utils/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>2 baris</sub> | utils package. |
| `cache.py`<br><sub>85 baris</sub> | Parse cache. Entries are keyed by file content hash, parser source hash and language.<br>`FORMAT = '1'`<br>`def default_dir() -> Path`<br>`def parser_fingerprint(parser) -> str` — Hash of the code that produces a model, so any parser change invalidates the cache.<br>`class ParseCache`<br>· `def __init__(directory: Path, fingerprint: str, writable=True)`<br>· `def get(rel, digest)`<br>· `def put(rel, digest, model)`<br><sub>+1 private/preview/lokal disembunyikan</sub> |
| `hashing.py`<br><sub>14 baris</sub> | `def sha256_file(path) -> str`<br>`def short_hash(text: str) -> str` |
| `logging.py`<br><sub>13 baris</sub> | `def setup(verbose: bool = False, quiet: bool = False) -> logging.Logger` |
| `paths.py`<br><sub>38 baris</sub> | `def is_within(child: Path, parent: Path) -> bool` — True if child is parent or lies inside it (compares inodes, so it also catches case-insen…<br>`def validate_paths(source: Path, output: Path)` — Resolve both paths and refuse any layout that could touch the source. |

### 5.5 `tests`  *(prefix bersama: `fixtures/shop/src/com/shop/`)*

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `conftest.py`<br><sub>64 baris</sub> | `write`<br>`tree`<br>`Analysis`<br>`__init__`<br>`uses` |
| `test_annotations.py`<br><sub>58 baris</sub> | 5 test: `test_placement_and_reversibility`, `test_crlf_bom_and_no_final_newline`, `test_marker_inside_raw_string_is_not_removed`, `test_running_twice_does_not_duplicate`, `test_block_goes_above_annotations_of_the_declaration` |
| `test_backup.py`<br><sub>89 baris</sub> | 6 test: `test_backups_are_numbered_and_never_removed`, `test_foreign_output_needs_force_and_is_backed_up`, `test_rollback_when_installation_fails`, `test_backup_rename_failure_keeps_target`, `test_copy_failure_leaves_everything_intact` … |
| `test_cache.py`<br><sub>69 baris</sub> | 6 test: `test_cache_hits_and_gives_identical_output`, `test_changed_file_is_a_cache_miss`, `test_cache_key_includes_parser_fingerprint`, `test_corrupt_entry_is_ignored_and_dry_run_writes_no_cache`, `test_group_readable_cache_directory_is_not_used` … |
| `test_integrity.py`<br><sub>68 baris</sub> | 8 test: `test_source_untouched_and_all_files_copied`, `test_dangerous_output_paths_are_refused`, `test_source_changed_during_run_fails`, `test_dry_run_writes_nothing`, `test_report_only_and_no_annotations` … |
| `test_kotlin_parser.py`<br><sub>60 baris</sub> | 4 test: `test_declaration_kinds`, `test_names_in_strings_and_comments_are_not_references`, `test_template_expressions_are_references`, `test_malformed_source_is_rejected` |
| `test_resolver.py`<br><sub>359 baris</sub> | 30 test: `test_simple_function_and_unused`, `test_overloads_by_type_and_count`, `test_ambiguous_overload_is_not_guessed`, `test_unknown_receiver_is_ambiguous`, `test_call_to_undeclared_function_is_a_library_value` … |
| `test_scanner.py`<br><sub>39 baris</sub> | 4 test: `test_discovery_and_excludes`, `test_symlinks_escaping_the_source_are_skipped`, `test_large_file`, `test_thousands_of_files` |

#### `data/`  — package `com.shop.data`

| File | Fungsi / deklarasi |
|---|---|
| `Repository.kt`<br><sub>56 baris</sub> | KDoc mentioning authenticate() must not count as a call.<br>`Repository`<br>`find`<br>`all`<br>`BaseRepository`<br>`log` |

#### `model/`  — package `com.shop.model`

| File | Fungsi / deklarasi |
|---|---|
| `Models.kt`<br><sub>24 baris</sub> | A user of the shop.<br>`User`<br>`id`<br>`name`<br>`score`<br>`Role` |

#### `ui/`  — package `com.shop.ui`

| File | Fungsi / deklarasi |
|---|---|
| `Screen.kt`<br><sub>46 baris</sub> | `badge`<br>`User`<br>`identity`<br>`unused`<br>`Screen` |

### 5.6 `(root)`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `.gitignore`<br><sub>10 baris</sub> | — |
| `CHANGELOG.md`<br><sub>15 baris</sub> | Changelog |
| `CONTRIBUTING.md`<br><sub>7 baris</sub> | Kontribusi |
| `LICENSE`<br><sub>22 baris</sub> | — |
| `README.md`<br><sub>109 baris</sub> | Source Navigator |
| `pyproject.toml`<br><sub>26 baris</sub> | — |
| `requirements.txt`<br><sub>3 baris</sub> | Dependensi Python (0 paket) |

---

## 7. Peta Pemanggilan Fungsi

Dokumen ini menunjukkan **di mana fungsi dipanggil** dan **di mana fungsi tujuan dideklarasikan**.

## Ringkasan

- Jumlah deklarasi fungsi: **239**
- Jumlah lokasi pemanggilan terdeteksi: **831**
- File yang memiliki pemanggilan: **32**

## Daftar pemanggilan per file

### `examples/after/Login.kt`

**1. `authenticate()`**

- Dipanggil pada: `examples/after/Login.kt:25`
- Pemanggil terdekat: `main()` (perkiraan: `examples/after/Login.kt:17`)
- Lokasi deklarasi yang cocok:
  - `examples/after/Login.kt:9` — `fun authenticate(user: String)`
- Tingkat kecocokan: `same-file-name-match`

---

### `examples/before/Login.kt`

**2. `authenticate()`**

- Dipanggil pada: `examples/before/Login.kt:4`
- Pemanggil terdekat: `main()` (perkiraan: `examples/before/Login.kt:3`)
- Lokasi deklarasi yang cocok:
  - `examples/before/Login.kt:1` — `fun authenticate(user: String)`
- Tingkat kecocokan: `same-file-name-match`

---

### `source_navigator/__main__.py`

**3. `main()`**

- Dipanggil pada: `source_navigator/__main__.py:4`
- Pemanggil terdekat: `<module>()` (perkiraan: `source_navigator/__main__.py:1`)
- Lokasi deklarasi yang cocok:
  - `examples/after/Login.kt:17` — `fun main()`
  - `examples/before/Login.kt:3` — `fun main()`
  - `source_navigator/cli.py:55` — `def main(argv=None)`
  - `tests/fixtures/shop/src/com/shop/ui/Screen.kt:43` — `fun main()`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/analyzer/inference.py`

**4. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:35`
- Pemanggil terdekat: `expand_alias()` (perkiraan: `source_navigator/analyzer/inference.py:31`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `name-match`

**5. `expand_alias()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:42`
- Pemanggil terdekat: `named_type()` (perkiraan: `source_navigator/analyzer/inference.py:39`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:31` — `def expand_alias(kind)`
- Tingkat kecocokan: `same-file`

**6. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:42`
- Pemanggil terdekat: `named_type()` (perkiraan: `source_navigator/analyzer/inference.py:39`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `name-match`

**7. `named_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:47`
- Pemanggil terdekat: `element_of()` (perkiraan: `source_navigator/analyzer/inference.py:44`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:39` — `def named_type(name, scope, file, arguments=())`
- Tingkat kecocokan: `same-file`

**8. `element_of()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:58`
- Pemanggil terdekat: `stdlib_member()` (perkiraan: `source_navigator/analyzer/inference.py:50`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:44` — `def element_of(kind, scope, file)`
- Tingkat kecocokan: `same-file`

**9. `argument_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:71`
- Pemanggil terdekat: `factory()` (perkiraan: `source_navigator/analyzer/inference.py:63`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:368` — `def argument_type(hint, ref)`
- Tingkat kecocokan: `name-match`

**10. `named_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:86`
- Pemanggil terdekat: `substitute()` (perkiraan: `source_navigator/analyzer/inference.py:77`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:39` — `def named_type(name, scope, file, arguments=())`
- Tingkat kecocokan: `same-file`

**11. `probe()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:95`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:28` — `def probe(symbol, chain)`
- Tingkat kecocokan: `same-file`

**12. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:97`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `name-match`

**13. `element_of()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:98`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:44` — `def element_of(kind, scope, file)`
- Tingkat kecocokan: `same-file`

**14. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:100`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `name-match`

**15. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:102`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `name-match`

**16. `element_of()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:107`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:44` — `def element_of(kind, scope, file)`
- Tingkat kecocokan: `same-file`

**17. `matching_extensions()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:108`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:198` — `def matching_extensions(name, type_name, type_symbols, file)`
- Tingkat kecocokan: `name-match`

**18. `lookup_name()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:111`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:172` — `def lookup_name(name, ref)`
- Tingkat kecocokan: `name-match`

**19. `named_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:118`
- Pemanggil terdekat: `lambda_parameter()` (perkiraan: `source_navigator/analyzer/inference.py:92`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:39` — `def named_type(name, scope, file, arguments=())`
- Tingkat kecocokan: `same-file`

**20. `argument_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:129`
- Pemanggil terdekat: `generic_result()` (perkiraan: `source_navigator/analyzer/inference.py:121`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:368` — `def argument_type(hint, ref)`
- Tingkat kecocokan: `name-match`

**21. `named_type()`**

- Dipanggil pada: `source_navigator/analyzer/inference.py:129`
- Pemanggil terdekat: `generic_result()` (perkiraan: `source_navigator/analyzer/inference.py:121`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:39` — `def named_type(name, scope, file, arguments=())`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/analyzer/relationships.py`

**22. `get()`**

- Dipanggil pada: `source_navigator/analyzer/relationships.py:31`
- Pemanggil terdekat: `relation_for()` (perkiraan: `source_navigator/analyzer/relationships.py:26`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/analyzer/resolver.py`

**23. `_assign_ids()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:51`
- Pemanggil terdekat: `__init__()` (perkiraan: `source_navigator/analyzer/resolver.py:29`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:54` — `@staticmethod def _assign_ids(models)`
- Tingkat kecocokan: `same-file`

**24. `short_hash()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:68`
- Pemanggil terdekat: `_assign_ids()` (perkiraan: `source_navigator/analyzer/resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/hashing.py:12` — `def short_hash(text: str) -> str`
- Tingkat kecocokan: `name-match`

**25. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:78`
- Pemanggil terdekat: `supertypes_of()` (perkiraan: `source_navigator/analyzer/resolver.py:71`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**26. `supertypes_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:89`
- Pemanggil terdekat: `member_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:71` — `def supertypes_of(cls, seen=None)`
- Tingkat kecocokan: `same-file`

**27. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:92`
- Pemanggil terdekat: `member_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**28. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:101`
- Pemanggil terdekat: `member_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**29. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:103`
- Pemanggil terdekat: `member_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**30. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:105`
- Pemanggil terdekat: `member_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**31. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:112`
- Pemanggil terdekat: `visible_top()` (perkiraan: `source_navigator/analyzer/resolver.py:111`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**32. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:120`
- Pemanggil terdekat: `package_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**33. `visible_top()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:123`
- Pemanggil terdekat: `package_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:111` — `def visible_top(package, name, file)`
- Tingkat kecocokan: `same-file`

**34. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:127`
- Pemanggil terdekat: `package_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**35. `visible_top()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:127`
- Pemanggil terdekat: `package_levels()` (perkiraan: `source_navigator/analyzer/resolver.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:111` — `def visible_top(package, name, file)`
- Tingkat kecocokan: `same-file`

**36. `chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:133`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**37. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:135`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**38. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:137`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**39. `package_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:141`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:115` — `def package_levels(name, file)`
- Tingkat kecocokan: `same-file`

**40. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:148`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**41. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:150`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**42. `prefer()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:151`
- Pemanggil terdekat: `lookup_type()` (perkiraan: `source_navigator/analyzer/resolver.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:153` — `def prefer(candidates, file)`
- Tingkat kecocokan: `same-file`

**43. `module_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:167`
- Pemanggil terdekat: `prefer()` (perkiraan: `source_navigator/analyzer/resolver.py:153`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:20` — `def module_of(path)`
- Tingkat kecocokan: `same-file`

**44. `source_set_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:168`
- Pemanggil terdekat: `prefer()` (perkiraan: `source_navigator/analyzer/resolver.py:153`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:24` — `def source_set_of(path)`
- Tingkat kecocokan: `same-file`

**45. `chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:174`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**46. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:176`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**47. `matching_extensions()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:177`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:198` — `def matching_extensions(name, type_name, type_symbols, file)`
- Tingkat kecocokan: `same-file`

**48. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:179`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**49. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:182`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**50. `context_receiver()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:184`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:212` — `def context_receiver(scope, ref)`
- Tingkat kecocokan: `same-file`

**51. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:186`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**52. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:188`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**53. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:190`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**54. `matching_extensions()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:191`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:198` — `def matching_extensions(name, type_name, type_symbols, file)`
- Tingkat kecocokan: `same-file`

**55. `package_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:192`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:115` — `def package_levels(name, file)`
- Tingkat kecocokan: `same-file`

**56. `chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:194`
- Pemanggil terdekat: `lookup_name()` (perkiraan: `source_navigator/analyzer/resolver.py:172`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**57. `supertypes_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:201`
- Pemanggil terdekat: `matching_extensions()` (perkiraan: `source_navigator/analyzer/resolver.py:198`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:71` — `def supertypes_of(cls, seen=None)`
- Tingkat kecocokan: `same-file`

**58. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:204`
- Pemanggil terdekat: `matching_extensions()` (perkiraan: `source_navigator/analyzer/resolver.py:198`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**59. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:218`
- Pemanggil terdekat: `context_receiver()` (perkiraan: `source_navigator/analyzer/resolver.py:212`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `same-file`

**60. `expand_alias()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:226`
- Pemanggil terdekat: `type_of()` (perkiraan: `source_navigator/analyzer/resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:31` — `def expand_alias(kind)`
- Tingkat kecocokan: `name-match`

**61. `generic_result()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:233`
- Pemanggil terdekat: `type_of()` (perkiraan: `source_navigator/analyzer/resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:121` — `def generic_result(function, ref)`
- Tingkat kecocokan: `name-match`

**62. `named_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:236`
- Pemanggil terdekat: `type_of()` (perkiraan: `source_navigator/analyzer/resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:39` — `def named_type(name, scope, file, arguments=())`
- Tingkat kecocokan: `name-match`

**63. `lambda_parameter()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:241`
- Pemanggil terdekat: `type_of()` (perkiraan: `source_navigator/analyzer/resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:92` — `def lambda_parameter(symbol)`
- Tingkat kecocokan: `name-match`

**64. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:243`
- Pemanggil terdekat: `type_of()` (perkiraan: `source_navigator/analyzer/resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `same-file`

**65. `chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:259`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**66. `context_receiver()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:268`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:212` — `def context_receiver(scope, ref)`
- Tingkat kecocokan: `same-file`

**67. `named_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:270`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:39` — `def named_type(name, scope, file, arguments=())`
- Tingkat kecocokan: `name-match`

**68. `supertypes_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:274`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:71` — `def supertypes_of(cls, seen=None)`
- Tingkat kecocokan: `same-file`

**69. `lookup_name()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:280`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:172` — `def lookup_name(name, ref)`
- Tingkat kecocokan: `same-file`

**70. `prefer()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:281`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:153` — `def prefer(candidates, file)`
- Tingkat kecocokan: `same-file`

**71. `factory()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:286`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:63` — `def factory(name, ref, after)`
- Tingkat kecocokan: `name-match`

**72. `resolve_qualified()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:288`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:345` — `def resolve_qualified(chain)`
- Tingkat kecocokan: `same-file`

**73. `type_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:294`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:223` — `def type_of(symbol, ref=None)`
- Tingkat kecocokan: `same-file`

**74. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:302`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**75. `matching_extensions()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:304`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:198` — `def matching_extensions(name, type_name, type_symbols, file)`
- Tingkat kecocokan: `same-file`

**76. `cast_members()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:306`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:334` — `def cast_members(variable, name, ref)`
- Tingkat kecocokan: `same-file`

**77. `stdlib_member()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:310`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:50` — `def stdlib_member(kind, name, ref)`
- Tingkat kecocokan: `name-match`

**78. `is_external()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:312`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:325` — `def is_external(kind)`
- Tingkat kecocokan: `same-file`

**79. `type_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:317`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:223` — `def type_of(symbol, ref=None)`
- Tingkat kecocokan: `same-file`

**80. `substitute()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:321`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/inference.py:77` — `def substitute(member, owner_kind, result, ref)`
- Tingkat kecocokan: `name-match`

**81. `lowest()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:322`
- Pemanggil terdekat: `resolve_chain()` (perkiraan: `source_navigator/analyzer/resolver.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/confidence.py:5` — `def lowest(*levels)`
- Tingkat kecocokan: `name-match`

**82. `chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:336`
- Pemanggil terdekat: `cast_members()` (perkiraan: `source_navigator/analyzer/resolver.py:334`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**83. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:340`
- Pemanggil terdekat: `cast_members()` (perkiraan: `source_navigator/analyzer/resolver.py:334`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**84. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:342`
- Pemanggil terdekat: `cast_members()` (perkiraan: `source_navigator/analyzer/resolver.py:334`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**85. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:349`
- Pemanggil terdekat: `resolve_qualified()` (perkiraan: `source_navigator/analyzer/resolver.py:345`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**86. `type_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:351`
- Pemanggil terdekat: `resolve_qualified()` (perkiraan: `source_navigator/analyzer/resolver.py:345`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:223` — `def type_of(symbol, ref=None)`
- Tingkat kecocokan: `same-file`

**87. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:361`
- Pemanggil terdekat: `expand_callables()` (perkiraan: `source_navigator/analyzer/resolver.py:357`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**88. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:372`
- Pemanggil terdekat: `argument_type()` (perkiraan: `source_navigator/analyzer/resolver.py:368`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `same-file`

**89. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:378`
- Pemanggil terdekat: `canonical()` (perkiraan: `source_navigator/analyzer/resolver.py:376`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**90. `canonical()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:380`
- Pemanggil terdekat: `canonical()` (perkiraan: `source_navigator/analyzer/resolver.py:376`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:376` — `def canonical(name, scope, file, depth=0)`
- Tingkat kecocokan: `same-file`

**91. `canonical()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:387`
- Pemanggil terdekat: `compatible()` (perkiraan: `source_navigator/analyzer/resolver.py:383`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:376` — `def canonical(name, scope, file, depth=0)`
- Tingkat kecocokan: `same-file`

**92. `canonical()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:388`
- Pemanggil terdekat: `compatible()` (perkiraan: `source_navigator/analyzer/resolver.py:383`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:376` — `def canonical(name, scope, file, depth=0)`
- Tingkat kecocokan: `same-file`

**93. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:393`
- Pemanggil terdekat: `compatible()` (perkiraan: `source_navigator/analyzer/resolver.py:383`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**94. `supertypes_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:395`
- Pemanggil terdekat: `compatible()` (perkiraan: `source_navigator/analyzer/resolver.py:383`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:71` — `def supertypes_of(cls, seen=None)`
- Tingkat kecocokan: `same-file`

**95. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:400`
- Pemanggil terdekat: `compatible()` (perkiraan: `source_navigator/analyzer/resolver.py:383`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**96. `argument_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:432`
- Pemanggil terdekat: `score()` (perkiraan: `source_navigator/analyzer/resolver.py:407`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:368` — `def argument_type(hint, ref)`
- Tingkat kecocokan: `same-file`

**97. `compatible()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:432`
- Pemanggil terdekat: `score()` (perkiraan: `source_navigator/analyzer/resolver.py:407`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:383` — `def compatible(actual, expected, candidate, ref, strict=False)`
- Tingkat kecocokan: `same-file`

**98. `expand_callables()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:444`
- Pemanggil terdekat: `select()` (perkiraan: `source_navigator/analyzer/resolver.py:441`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:357` — `def expand_callables(candidates)`
- Tingkat kecocokan: `same-file`

**99. `score()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:445`
- Pemanggil terdekat: `select()` (perkiraan: `source_navigator/analyzer/resolver.py:441`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:407` — `def score(candidate, ref)`
- Tingkat kecocokan: `same-file`

**100. `prefer()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:460`
- Pemanggil terdekat: `select()` (perkiraan: `source_navigator/analyzer/resolver.py:441`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:153` — `def prefer(candidates, file)`
- Tingkat kecocokan: `same-file`

**101. `bind_operator()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:472`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/analyzer/resolver.py:466`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:488` — `def bind_operator(ref, relationships, unresolved)`
- Tingkat kecocokan: `same-file`

**102. `bind()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:474`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/analyzer/resolver.py:466`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:515` — `def bind(ref, relationships, unresolved)`
- Tingkat kecocokan: `same-file`

**103. `imports()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:475`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/analyzer/resolver.py:466`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:585` — `def imports(model, relationships)`
- Tingkat kecocokan: `same-file`

**104. `overrides()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:476`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/analyzer/resolver.py:466`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:591` — `def overrides(model, relationships)`
- Tingkat kecocokan: `same-file`

**105. `type_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:482`
- Pemanggil terdekat: `invoke_target()` (perkiraan: `source_navigator/analyzer/resolver.py:479`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:223` — `def type_of(symbol, ref=None)`
- Tingkat kecocokan: `same-file`

**106. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:485`
- Pemanggil terdekat: `invoke_target()` (perkiraan: `source_navigator/analyzer/resolver.py:479`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**107. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:492`
- Pemanggil terdekat: `bind_operator()` (perkiraan: `source_navigator/analyzer/resolver.py:488`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `same-file`

**108. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:495`
- Pemanggil terdekat: `bind_operator()` (perkiraan: `source_navigator/analyzer/resolver.py:488`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**109. `matching_extensions()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:497`
- Pemanggil terdekat: `bind_operator()` (perkiraan: `source_navigator/analyzer/resolver.py:488`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:198` — `def matching_extensions(name, type_name, type_symbols, file)`
- Tingkat kecocokan: `same-file`

**110. `select()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:501`
- Pemanggil terdekat: `bind_operator()` (perkiraan: `source_navigator/analyzer/resolver.py:488`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:441` — `def select(candidates, ref, confidence)`
- Tingkat kecocokan: `same-file`

**111. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:509`
- Pemanggil terdekat: `bind_operator()` (perkiraan: `source_navigator/analyzer/resolver.py:488`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**112. `relation_for()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:523`
- Pemanggil terdekat: `emit()` (perkiraan: `source_navigator/analyzer/resolver.py:520`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/relationships.py:26` — `def relation_for(ref, target)`
- Tingkat kecocokan: `name-match`

**113. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:525`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**114. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:529`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**115. `lookup_name()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:532`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:172` — `def lookup_name(name, ref)`
- Tingkat kecocokan: `same-file`

**116. `invoke_target()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:537`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:479` — `def invoke_target(candidates, ref)`
- Tingkat kecocokan: `same-file`

**117. `select()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:543`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:441` — `def select(candidates, ref, confidence)`
- Tingkat kecocokan: `same-file`

**118. `resolve_chain()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:551`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:249` — `def resolve_chain(chain, ref)`
- Tingkat kecocokan: `same-file`

**119. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:555`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**120. `select()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:556`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:441` — `def select(candidates, ref, confidence)`
- Tingkat kecocokan: `same-file`

**121. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:561`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**122. `lookup_type()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:562`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:130` — `def lookup_type(name, scope, file)`
- Tingkat kecocokan: `same-file`

**123. `member_levels()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:568`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:87` — `def member_levels(cls, name, static=False)`
- Tingkat kecocokan: `same-file`

**124. `cast_members()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:570`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:334` — `def cast_members(variable, name, ref)`
- Tingkat kecocokan: `same-file`

**125. `matching_extensions()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:571`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:198` — `def matching_extensions(name, type_name, type_symbols, file)`
- Tingkat kecocokan: `same-file`

**126. `lowest()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:572`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/confidence.py:5` — `def lowest(*levels)`
- Tingkat kecocokan: `name-match`

**127. `select()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:574`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:441` — `def select(candidates, ref, confidence)`
- Tingkat kecocokan: `same-file`

**128. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:579`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**129. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:580`
- Pemanggil terdekat: `bind()` (perkiraan: `source_navigator/analyzer/resolver.py:515`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**130. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:588`
- Pemanggil terdekat: `imports()` (perkiraan: `source_navigator/analyzer/resolver.py:585`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**131. `prefer()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:588`
- Pemanggil terdekat: `imports()` (perkiraan: `source_navigator/analyzer/resolver.py:585`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:153` — `def prefer(candidates, file)`
- Tingkat kecocokan: `same-file`

**132. `supertypes_of()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:595`
- Pemanggil terdekat: `overrides()` (perkiraan: `source_navigator/analyzer/resolver.py:591`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:71` — `def supertypes_of(cls, seen=None)`
- Tingkat kecocokan: `same-file`

**133. `get()`**

- Dipanggil pada: `source_navigator/analyzer/resolver.py:596`
- Pemanggil terdekat: `overrides()` (perkiraan: `source_navigator/analyzer/resolver.py:591`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/analyzer/scopes.py`

**134. `chain()`**

- Dipanggil pada: `source_navigator/analyzer/scopes.py:27`
- Pemanggil terdekat: `is_type_param()` (perkiraan: `source_navigator/analyzer/scopes.py:26`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/annotator/formatter.py`

**135. `_clean()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:13`
- Pemanggil terdekat: `declaration_lines()` (perkiraan: `source_navigator/annotator/formatter.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:8` — `def _clean(text)`
- Tingkat kecocokan: `same-file`

**136. `_possible()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:15`
- Pemanggil terdekat: `declaration_lines()` (perkiraan: `source_navigator/annotator/formatter.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:23` — `def _possible(items)`
- Tingkat kecocokan: `same-file`

**137. `_clean()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:17`
- Pemanggil terdekat: `declaration_lines()` (perkiraan: `source_navigator/annotator/formatter.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:8` — `def _clean(text)`
- Tingkat kecocokan: `same-file`

**138. `_possible()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:20`
- Pemanggil terdekat: `declaration_lines()` (perkiraan: `source_navigator/annotator/formatter.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:23` — `def _possible(items)`
- Tingkat kecocokan: `same-file`

**139. `lowest()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:20`
- Pemanggil terdekat: `declaration_lines()` (perkiraan: `source_navigator/annotator/formatter.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/confidence.py:5` — `def lowest(*levels)`
- Tingkat kecocokan: `name-match`

**140. `_clean()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:27`
- Pemanggil terdekat: `_possible()` (perkiraan: `source_navigator/annotator/formatter.py:23`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:8` — `def _clean(text)`
- Tingkat kecocokan: `same-file`

**141. `_clean()`**

- Dipanggil pada: `source_navigator/annotator/formatter.py:35`
- Pemanggil terdekat: `reference_lines()` (perkiraan: `source_navigator/annotator/formatter.py:33`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:8` — `def _clean(text)`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/annotator/insertion.py`

**142. `lex()`**

- Dipanggil pada: `source_navigator/annotator/insertion.py:11`
- Pemanggil terdekat: `strip_navigation()` (perkiraan: `source_navigator/annotator/insertion.py:5`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:19` — `@abstractmethod def lex(text: str) -> list`
  - `source_navigator/parsers/kotlin/parser.py:203` — `def lex(text)`
- Tingkat kecocokan: `name-match`

**143. `get()`**

- Dipanggil pada: `source_navigator/annotator/insertion.py:18`
- Pemanggil terdekat: `strip_navigation()` (perkiraan: `source_navigator/annotator/insertion.py:5`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**144. `lex()`**

- Dipanggil pada: `source_navigator/annotator/insertion.py:47`
- Pemanggil terdekat: `insert_navigation()` (perkiraan: `source_navigator/annotator/insertion.py:44`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:19` — `@abstractmethod def lex(text: str) -> list`
  - `source_navigator/parsers/kotlin/parser.py:203` — `def lex(text)`
- Tingkat kecocokan: `name-match`

**145. `safe_line()`**

- Dipanggil pada: `source_navigator/annotator/insertion.py:50`
- Pemanggil terdekat: `insert_navigation()` (perkiraan: `source_navigator/annotator/insertion.py:44`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:31` — `def safe_line(line, tokens)`
- Tingkat kecocokan: `same-file`

**146. `block()`**

- Dipanggil pada: `source_navigator/annotator/insertion.py:60`
- Pemanggil terdekat: `insert_navigation()` (perkiraan: `source_navigator/annotator/insertion.py:44`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:39` — `def block(sections, prefix, indent)`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/annotator/validator.py`

**147. `lex()`**

- Dipanggil pada: `source_navigator/annotator/validator.py:5`
- Pemanggil terdekat: `code_tokens()` (perkiraan: `source_navigator/annotator/validator.py:4`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:19` — `@abstractmethod def lex(text: str) -> list`
  - `source_navigator/parsers/kotlin/parser.py:203` — `def lex(text)`
- Tingkat kecocokan: `name-match`

**148. `strip_navigation()`**

- Dipanggil pada: `source_navigator/annotator/validator.py:10`
- Pemanggil terdekat: `validate_annotation()` (perkiraan: `source_navigator/annotator/validator.py:8`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:5` — `def strip_navigation(text, parser)`
- Tingkat kecocokan: `name-match`

**149. `code_tokens()`**

- Dipanggil pada: `source_navigator/annotator/validator.py:11`
- Pemanggil terdekat: `validate_annotation()` (perkiraan: `source_navigator/annotator/validator.py:8`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/validator.py:4` — `def code_tokens(text, parser)`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/cli.py`

**150. `next_backup_path()`**

- Dipanggil pada: `source_navigator/cli.py:45`
- Pemanggil terdekat: `plan_text()` (perkiraan: `source_navigator/cli.py:39`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/backup.py:5` — `def next_backup_path(target: Path) -> Path`
- Tingkat kecocokan: `name-match`

**151. `build_parser()`**

- Dipanggil pada: `source_navigator/cli.py:56`
- Pemanggil terdekat: `main()` (perkiraan: `source_navigator/cli.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/cli.py:15` — `def build_parser()`
- Tingkat kecocokan: `same-file`

**152. `setup()`**

- Dipanggil pada: `source_navigator/cli.py:61`
- Pemanggil terdekat: `main()` (perkiraan: `source_navigator/cli.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/logging.py:5` — `def setup(verbose: bool = False, quiet: bool = False) -> logging.Logger`
- Tingkat kecocokan: `name-match`

**153. `resolve()`**

- Dipanggil pada: `source_navigator/cli.py:65`
- Pemanggil terdekat: `main()` (perkiraan: `source_navigator/cli.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**154. `validate_paths()`**

- Dipanggil pada: `source_navigator/cli.py:67`
- Pemanggil terdekat: `main()` (perkiraan: `source_navigator/cli.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/paths.py:21` — `def validate_paths(source: Path, output: Path)`
- Tingkat kecocokan: `name-match`

**155. `plan_text()`**

- Dipanggil pada: `source_navigator/cli.py:71`
- Pemanggil terdekat: `main()` (perkiraan: `source_navigator/cli.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/cli.py:39` — `def plan_text(config)`
- Tingkat kecocokan: `same-file`

**156. `run()`**

- Dipanggil pada: `source_navigator/cli.py:72`
- Pemanggil terdekat: `main()` (perkiraan: `source_navigator/cli.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:466` — `def run()`
  - `source_navigator/output/builder.py:174` — `def run(config)`
- Tingkat kecocokan: `name-match`

**157. `main()`**

- Dipanggil pada: `source_navigator/cli.py:104`
- Pemanggil terdekat: `<module>()` (perkiraan: `source_navigator/cli.py:1`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/cli.py:55` — `def main(argv=None)`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/output/builder.py`

**158. `read_text()`**

- Dipanggil pada: `source_navigator/output/builder.py:50`
- Pemanggil terdekat: `is_generated()` (perkiraan: `source_navigator/output/builder.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `same-file`

**159. `take_snapshot()`**

- Dipanggil pada: `source_navigator/output/builder.py:56`
- Pemanggil terdekat: `scan_source()` (perkiraan: `source_navigator/output/builder.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/filesystem.py:18` — `def take_snapshot(root: Path) -> Snapshot`
- Tingkat kecocokan: `name-match`

**160. `is_generated()`**

- Dipanggil pada: `source_navigator/output/builder.py:59`
- Pemanggil terdekat: `scan_source()` (perkiraan: `source_navigator/output/builder.py:55`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:48` — `def is_generated(directory)`
- Tingkat kecocokan: `same-file`

**161. `default_dir()`**

- Dipanggil pada: `source_navigator/output/builder.py:69`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:17` — `def default_dir() -> Path`
- Tingkat kecocokan: `name-match`

**162. `parser_fingerprint()`**

- Dipanggil pada: `source_navigator/output/builder.py:69`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:22` — `def parser_fingerprint(parser) -> str`
- Tingkat kecocokan: `name-match`

**163. `discover()`**

- Dipanggil pada: `source_navigator/output/builder.py:72`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/discovery.py:5` — `def discover(snap: Snapshot, extensions, analysis_filter: AnalysisFilter) -> list`
- Tingkat kecocokan: `name-match`

**164. `read_text()`**

- Dipanggil pada: `source_navigator/output/builder.py:77`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `same-file`

**165. `strip_navigation()`**

- Dipanggil pada: `source_navigator/output/builder.py:78`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:5` — `def strip_navigation(text, parser)`
- Tingkat kecocokan: `name-match`

**166. `sha256_file()`**

- Dipanggil pada: `source_navigator/output/builder.py:79`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/hashing.py:4` — `def sha256_file(path) -> str`
- Tingkat kecocokan: `name-match`

**167. `get()`**

- Dipanggil pada: `source_navigator/output/builder.py:80`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**168. `parse()`**

- Dipanggil pada: `source_navigator/output/builder.py:82`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:15` — `@abstractmethod def parse(path: str, text: str)`
  - `source_navigator/parsers/kotlin/parser.py:206` — `def parse(path, text)`
- Tingkat kecocokan: `name-match`

**169. `put()`**

- Dipanggil pada: `source_navigator/output/builder.py:84`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:66` — `def put(rel, digest, model)`
- Tingkat kecocokan: `name-match`

**170. `resolve()`**

- Dipanggil pada: `source_navigator/output/builder.py:98`
- Pemanggil terdekat: `analyze()` (perkiraan: `source_navigator/output/builder.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**171. `declaration_lines()`**

- Dipanggil pada: `source_navigator/output/builder.py:123`
- Pemanggil terdekat: `plan_annotations()` (perkiraan: `source_navigator/output/builder.py:107`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:12` — `def declaration_lines(symbol, uses, possible=())`
- Tingkat kecocokan: `name-match`

**172. `get()`**

- Dipanggil pada: `source_navigator/output/builder.py:127`
- Pemanggil terdekat: `plan_annotations()` (perkiraan: `source_navigator/output/builder.py:107`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**173. `reference_lines()`**

- Dipanggil pada: `source_navigator/output/builder.py:128`
- Pemanggil terdekat: `plan_annotations()` (perkiraan: `source_navigator/output/builder.py:107`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/formatter.py:33` — `def reference_lines(rel)`
- Tingkat kecocokan: `name-match`

**174. `write()`**

- Dipanggil pada: `source_navigator/output/builder.py:139`
- Pemanggil terdekat: `write_preserving_mode()` (perkiraan: `source_navigator/output/builder.py:134`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**175. `plan_annotations()`**

- Dipanggil pada: `source_navigator/output/builder.py:145`
- Pemanggil terdekat: `annotate()` (perkiraan: `source_navigator/output/builder.py:144`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:107` — `def plan_annotations(result)`
- Tingkat kecocokan: `same-file`

**176. `read_text()`**

- Dipanggil pada: `source_navigator/output/builder.py:148`
- Pemanggil terdekat: `annotate()` (perkiraan: `source_navigator/output/builder.py:144`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `same-file`

**177. `strip_navigation()`**

- Dipanggil pada: `source_navigator/output/builder.py:149`
- Pemanggil terdekat: `annotate()` (perkiraan: `source_navigator/output/builder.py:144`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:5` — `def strip_navigation(text, parser)`
- Tingkat kecocokan: `name-match`

**178. `insert_navigation()`**

- Dipanggil pada: `source_navigator/output/builder.py:150`
- Pemanggil terdekat: `annotate()` (perkiraan: `source_navigator/output/builder.py:144`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:44` — `def insert_navigation(text, sections_by_line, parser)`
- Tingkat kecocokan: `name-match`

**179. `validate_annotation()`**

- Dipanggil pada: `source_navigator/output/builder.py:151`
- Pemanggil terdekat: `annotate()` (perkiraan: `source_navigator/output/builder.py:144`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/validator.py:8` — `def validate_annotation(original, annotated, parser)`
- Tingkat kecocokan: `name-match`

**180. `write_preserving_mode()`**

- Dipanggil pada: `source_navigator/output/builder.py:154`
- Pemanggil terdekat: `annotate()` (perkiraan: `source_navigator/output/builder.py:144`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:134` — `def write_preserving_mode(path, data)`
- Tingkat kecocokan: `same-file`

**181. `sha256_file()`**

- Dipanggil pada: `source_navigator/output/builder.py:163`
- Pemanggil terdekat: `verify_copy()` (perkiraan: `source_navigator/output/builder.py:158`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/hashing.py:4` — `def sha256_file(path) -> str`
- Tingkat kecocokan: `name-match`

**182. `scan_source()`**

- Dipanggil pada: `source_navigator/output/builder.py:168`
- Pemanggil terdekat: `verify_source()` (perkiraan: `source_navigator/output/builder.py:167`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:55` — `def scan_source(config)`
- Tingkat kecocokan: `same-file`

**183. `get()`**

- Dipanggil pada: `source_navigator/output/builder.py:170`
- Pemanggil terdekat: `verify_source()` (perkiraan: `source_navigator/output/builder.py:167`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**184. `get_parser()`**

- Dipanggil pada: `source_navigator/output/builder.py:175`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/registry.py:4` — `def get_parser(language: str)`
- Tingkat kecocokan: `name-match`

**185. `scan_source()`**

- Dipanggil pada: `source_navigator/output/builder.py:177`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:55` — `def scan_source(config)`
- Tingkat kecocokan: `same-file`

**186. `analyze()`**

- Dipanggil pada: `source_navigator/output/builder.py:179`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
- Tingkat kecocokan: `same-file`

**187. `is_generated()`**

- Dipanggil pada: `source_navigator/output/builder.py:181`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:48` — `def is_generated(directory)`
- Tingkat kecocokan: `same-file`

**188. `copy_snapshot()`**

- Dipanggil pada: `source_navigator/output/builder.py:189`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/filesystem.py:46` — `def copy_snapshot(source: Path, dest: Path, snap: Snapshot) -> None`
- Tingkat kecocokan: `name-match`

**189. `verify_copy()`**

- Dipanggil pada: `source_navigator/output/builder.py:190`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:158` — `def verify_copy(staging, snap, annotated)`
- Tingkat kecocokan: `same-file`

**190. `analyze()`**

- Dipanggil pada: `source_navigator/output/builder.py:192`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
- Tingkat kecocokan: `same-file`

**191. `annotate()`**

- Dipanggil pada: `source_navigator/output/builder.py:194`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:144` — `def annotate(staging, result, parser)`
- Tingkat kecocokan: `same-file`

**192. `verify_copy()`**

- Dipanggil pada: `source_navigator/output/builder.py:196`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:158` — `def verify_copy(staging, snap, annotated)`
- Tingkat kecocokan: `same-file`

**193. `verify_source()`**

- Dipanggil pada: `source_navigator/output/builder.py:197`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:167` — `def verify_source(config, snap)`
- Tingkat kecocokan: `same-file`

**194. `write_reports()`**

- Dipanggil pada: `source_navigator/output/builder.py:205`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/report.py:93` — `def write_reports(directory, result, original_hashes)`
- Tingkat kecocokan: `name-match`

**195. `commit()`**

- Dipanggil pada: `source_navigator/output/builder.py:206`
- Pemanggil terdekat: `run()` (perkiraan: `source_navigator/output/builder.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/transaction.py:32` — `def commit()`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/output/report.py`

**196. `build_data()`**

- Dipanggil pada: `source_navigator/output/report.py:94`
- Pemanggil terdekat: `write_reports()` (perkiraan: `source_navigator/output/report.py:93`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/report.py:11` — `def build_data(result)`
- Tingkat kecocokan: `same-file`

**197. `to_markdown()`**

- Dipanggil pada: `source_navigator/output/report.py:100`
- Pemanggil terdekat: `write_reports()` (perkiraan: `source_navigator/output/report.py:93`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/report.py:54` — `def to_markdown(data)`
- Tingkat kecocokan: `same-file`

**198. `write()`**

- Dipanggil pada: `source_navigator/output/report.py:102`
- Pemanggil terdekat: `write_reports()` (perkiraan: `source_navigator/output/report.py:93`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/output/transaction.py`

**199. `next_backup_path()`**

- Dipanggil pada: `source_navigator/output/transaction.py:34`
- Pemanggil terdekat: `commit()` (perkiraan: `source_navigator/output/transaction.py:32`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/backup.py:5` — `def next_backup_path(target: Path) -> Path`
- Tingkat kecocokan: `name-match`

**200. `_rollback()`**

- Dipanggil pada: `source_navigator/output/transaction.py:42`
- Pemanggil terdekat: `commit()` (perkiraan: `source_navigator/output/transaction.py:32`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/transaction.py:49` — `def _rollback(backup)`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/parsers/kotlin/declarations.py`

**201. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:22`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**202. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:25`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**203. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:27`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**204. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:30`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**205. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:30`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**206. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:33`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**207. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:33`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**208. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:35`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**209. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:39`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**210. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:40`
- Pemanggil terdekat: `declaration_start()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**211. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:51`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `name-match`

**212. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:51`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**213. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:52`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**214. `declare_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:54`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:108` — `def declare_type(c, start, keyword, modifiers, scope)`
- Tingkat kecocokan: `same-file`

**215. `declare_function()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:56`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:269` — `def declare_function(c, start, keyword, modifiers, scope)`
- Tingkat kecocokan: `same-file`

**216. `declare_property()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:58`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:344` — `def declare_property(c, start, keyword, modifiers, scope)`
- Tingkat kecocokan: `same-file`

**217. `declare_constructor()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:60`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:253` — `def declare_constructor(c, start, keyword, modifiers, scope)`
- Tingkat kecocokan: `same-file`

**218. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:61`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**219. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:62`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**220. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:65`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**221. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:65`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**222. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:66`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**223. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:66`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**224. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:68`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**225. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:69`
- Pemanggil terdekat: `declare()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:48`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**226. `chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:76`
- Pemanggil terdekat: `symbol()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:74`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**227. `declare()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:79`
- Pemanggil terdekat: `symbol()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:74`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:48` — `def declare(c, start, keyword, modifiers, scope)`
- Tingkat kecocokan: `same-file`

**228. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:85`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**229. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:85`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**230. `get()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:89`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**231. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:89`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**232. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:90`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**233. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:90`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**234. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:91`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**235. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:92`
- Pemanggil terdekat: `parameter_names()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:84`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**236. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:96`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**237. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:96`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**238. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:100`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**239. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:100`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**240. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:101`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**241. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:102`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**242. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:103`
- Pemanggil terdekat: `type_parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:95`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**243. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:109`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**244. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:117`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**245. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:118`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**246. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:121`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**247. `anonymous_object()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:123`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:174` — `def anonymous_object(c, keyword, scope)`
- Tingkat kecocokan: `same-file`

**248. `parameter_names()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:126`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:84` — `@staticmethod def parameter_names(c, i)`
- Tingkat kecocokan: `same-file`

**249. `type_parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:127`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:95` — `def type_parameters(c, i, scope)`
- Tingkat kecocokan: `same-file`

**250. `declaration_start()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:128`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:18` — `def declaration_start(c, i)`
- Tingkat kecocokan: `same-file`

**251. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:129`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**252. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:131`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `name-match`

**253. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:131`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**254. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:133`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**255. `parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:134`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:208` — `def parameters(c, opening, scope, properties_in=None)`
- Tingkat kecocokan: `same-file`

**256. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:136`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**257. `supertype_list()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:137`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:149` — `def supertype_list(c, i, scope, symbol=None)`
- Tingkat kecocokan: `same-file`

**258. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:138`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**259. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:139`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**260. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:141`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**261. `enum_entries()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:145`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:184` — `def enum_entries(c, i, close, owner)`
- Tingkat kecocokan: `same-file`

**262. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:146`
- Pemanggil terdekat: `declare_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:108`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**263. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:151`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**264. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:154`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**265. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:157`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**266. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:159`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**267. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:161`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**268. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:162`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**269. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:166`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**270. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:170`
- Pemanggil terdekat: `supertype_list()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:149`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**271. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:177`
- Pemanggil terdekat: `anonymous_object()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**272. `supertype_list()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:178`
- Pemanggil terdekat: `anonymous_object()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:149` — `def supertype_list(c, i, scope, symbol=None)`
- Tingkat kecocokan: `same-file`

**273. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:179`
- Pemanggil terdekat: `anonymous_object()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**274. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:180`
- Pemanggil terdekat: `anonymous_object()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:174`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**275. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:186`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**276. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:187`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `name-match`

**277. `declaration_start()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:188`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:18` — `def declaration_start(c, i)`
- Tingkat kecocokan: `same-file`

**278. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:188`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**279. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:190`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**280. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:193`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**281. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:194`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `name-match`

**282. `call_args()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:195`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:249` — `def call_args(c, opening)`
- Tingkat kecocokan: `name-match`

**283. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:197`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**284. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:199`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**285. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:200`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**286. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:202`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**287. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:206`
- Pemanggil terdekat: `enum_entries()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:184`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**288. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:212`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**289. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:213`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**290. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:214`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `name-match`

**291. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:216`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**292. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:218`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**293. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:220`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**294. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:224`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**295. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:225`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**296. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:226`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**297. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:230`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**298. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:233`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**299. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:234`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**300. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:236`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**301. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:236`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**302. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:239`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**303. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:243`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**304. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:246`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**305. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:248`
- Pemanggil terdekat: `parameters()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:208`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**306. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:255`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**307. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:257`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**308. `parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:259`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:208` — `def parameters(c, opening, scope, properties_in=None)`
- Tingkat kecocokan: `same-file`

**309. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:261`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**310. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:262`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**311. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:264`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**312. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:265`
- Pemanggil terdekat: `declare_constructor()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:253`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**313. `type_parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:271`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:95` — `def type_parameters(c, i, scope)`
- Tingkat kecocokan: `same-file`

**314. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:274`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**315. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:274`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**316. `after_generics()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:275`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:320` — `@staticmethod def after_generics(c, i)`
- Tingkat kecocokan: `same-file`

**317. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:276`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**318. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:279`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**319. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:283`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**320. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:285`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**321. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:287`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**322. `receiver_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:288`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:313` — `def receiver_type(c, start, dot, scope)`
- Tingkat kecocokan: `same-file`

**323. `parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:290`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:208` — `def parameters(c, opening, scope, properties_in=None)`
- Tingkat kecocokan: `same-file`

**324. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:293`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**325. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:294`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**326. `parameter_names()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:298`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:84` — `@staticmethod def parameter_names(c, i)`
- Tingkat kecocokan: `same-file`

**327. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:299`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**328. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:300`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**329. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:302`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**330. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:303`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**331. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:305`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**332. `expression_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:306`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:326` — `def expression_end(c, i)`
- Tingkat kecocokan: `same-file`

**333. `initializer_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:308`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:388` — `def initializer_chain(c, i)`
- Tingkat kecocokan: `same-file`

**334. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:309`
- Pemanggil terdekat: `declare_function()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:269`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**335. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:316`
- Pemanggil terdekat: `receiver_type()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:313`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**336. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:321`
- Pemanggil terdekat: `after_generics()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:320`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**337. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:322`
- Pemanggil terdekat: `after_generics()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:320`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**338. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:323`
- Pemanggil terdekat: `after_generics()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:320`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**339. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:324`
- Pemanggil terdekat: `after_generics()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:320`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**340. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:328`
- Pemanggil terdekat: `expression_end()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:326`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**341. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:331`
- Pemanggil terdekat: `expression_end()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:326`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**342. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:337`
- Pemanggil terdekat: `expression_end()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:326`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**343. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:338`
- Pemanggil terdekat: `expression_end()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:326`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**344. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:339`
- Pemanggil terdekat: `expression_end()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:326`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**345. `type_parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:346`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:95` — `def type_parameters(c, i, scope)`
- Tingkat kecocokan: `same-file`

**346. `chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:347`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:20` — `def chain()`
- Tingkat kecocokan: `name-match`

**347. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:349`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**348. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:351`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**349. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:351`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**350. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:352`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**351. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:353`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**352. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:354`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**353. `initializer_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:356`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:388` — `def initializer_chain(c, i)`
- Tingkat kecocokan: `same-file`

**354. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:356`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**355. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:357`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**356. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:357`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**357. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:359`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `name-match`

**358. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:362`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**359. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:364`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**360. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:364`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**361. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:368`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**362. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:370`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**363. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:372`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `same-file`

**364. `receiver_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:374`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:313` — `def receiver_type(c, start, dot, scope)`
- Tingkat kecocokan: `same-file`

**365. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:377`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**366. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:378`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**367. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:380`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**368. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:381`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**369. `initializer_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:382`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:388` — `def initializer_chain(c, i)`
- Tingkat kecocokan: `same-file`

**370. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:383`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**371. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:383`
- Pemanggil terdekat: `declare_property()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:344`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**372. `expression_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:392`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:326` — `def expression_end(c, i)`
- Tingkat kecocokan: `same-file`

**373. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:395`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**374. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:397`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**375. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:399`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**376. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:399`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**377. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:400`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**378. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:402`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**379. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:404`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**380. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:406`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**381. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:409`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**382. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:412`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `name-match`

**383. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:415`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**384. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:418`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `name-match`

**385. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:418`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**386. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:420`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**387. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:422`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**388. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:424`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**389. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/declarations.py:427`
- Pemanggil terdekat: `initializer_chain()` (perkiraan: `source_navigator/parsers/kotlin/declarations.py:388`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/parsers/kotlin/lexer.py`

**390. `_code()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:38`
- Pemanggil terdekat: `tokens()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:37`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:41` — `def _code(i, in_template)`
- Tingkat kecocokan: `same-file`

**391. `find()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:45`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:8` — `fun find(id: Int): T?`
- Tingkat kecocokan: `name-match`

**392. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:47`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**393. `find()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:61`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:8` — `fun find(id: Int): T?`
- Tingkat kecocokan: `name-match`

**394. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:63`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**395. `_block_comment()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:66`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:117` — `def _block_comment(i)`
- Tingkat kecocokan: `same-file`

**396. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:67`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**397. `_string()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:71`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:130` — `def _string(i)`
- Tingkat kecocokan: `same-file`

**398. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:72`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**399. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:80`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**400. `find()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:83`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:8` — `fun find(id: Int): T?`
- Tingkat kecocokan: `name-match`

**401. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:86`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**402. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:94`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**403. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:101`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**404. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:111`
- Pemanggil terdekat: `_code()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:41`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

**405. `_code()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:148`
- Pemanggil terdekat: `_string()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:41` — `def _code(i, in_template)`
- Tingkat kecocokan: `same-file`

**406. `_token()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/lexer.py:155`
- Pemanggil terdekat: `_string()` (perkiraan: `source_navigator/parsers/kotlin/lexer.py:130`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:31` — `def _token(kind, start, end, inner=None)`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/parsers/kotlin/parser.py`

**407. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:19`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**408. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:20`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `name-match`

**409. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:21`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**410. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:22`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**411. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:23`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**412. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:24`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**413. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:25`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**414. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:34`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**415. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:35`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**416. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:37`
- Pemanggil terdekat: `header()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**417. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:45`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**418. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:49`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**419. `declaration_start()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:52`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:18` — `def declaration_start(c, i)`
- Tingkat kecocokan: `name-match`

**420. `declare()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:54`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:17` — `def declare(symbol)`
  - `source_navigator/parsers/kotlin/declarations.py:48` — `def declare(c, start, keyword, modifiers, scope)`
- Tingkat kecocokan: `name-match`

**421. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:56`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**422. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:59`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `name-match`

**423. `braces()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:61`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:105` — `def braces(c, opening, scope)`
- Tingkat kecocokan: `same-file`

**424. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:64`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**425. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:65`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**426. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:66`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**427. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:66`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**428. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:67`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**429. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:68`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**430. `for_loop()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:69`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:135` — `def for_loop(c, i, scope)`
- Tingkat kecocokan: `same-file`

**431. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:70`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**432. `catch_block()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:71`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:160` — `def catch_block(c, i, scope)`
- Tingkat kecocokan: `same-file`

**433. `is_accessor()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:72`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:171` — `@staticmethod def is_accessor(c, i, scope)`
- Tingkat kecocokan: `same-file`

**434. `accessor()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:73`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:176` — `def accessor(c, i, scope)`
- Tingkat kecocokan: `same-file`

**435. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:74`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**436. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:75`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**437. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:77`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**438. `name_use()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:79`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:268` — `def name_use(c, i, scope)`
- Tingkat kecocokan: `name-match`

**439. `operator_use()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:84`
- Pemanggil terdekat: `walk()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:352` — `def operator_use(c, i, scope)`
- Tingkat kecocokan: `name-match`

**440. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:90`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**441. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:95`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**442. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:95`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**443. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:98`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**444. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:100`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `name-match`

**445. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:102`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `name-match`

**446. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:102`
- Pemanggil terdekat: `lambda_context()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:87`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**447. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:107`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**448. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:108`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**449. `lambda_context()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:110`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:87` — `def lambda_context(c, opening)`
- Tingkat kecocokan: `same-file`

**450. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:117`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**451. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:117`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**452. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:119`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**453. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:122`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**454. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:123`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `name-match`

**455. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:125`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**456. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:126`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**457. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:131`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `name-match`

**458. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:133`
- Pemanggil terdekat: `braces()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:105`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**459. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:141`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**460. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:142`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**461. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:142`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**462. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:143`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `name-match`

**463. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:144`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**464. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:145`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**465. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:148`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**466. `simple_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:149`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:224` — `def simple_chain(c, start, end)`
- Tingkat kecocokan: `name-match`

**467. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:152`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**468. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:153`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**469. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:154`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**470. `expression_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:156`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:326` — `def expression_end(c, i)`
- Tingkat kecocokan: `name-match`

**471. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:157`
- Pemanggil terdekat: `for_loop()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:135`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**472. `parameters()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:164`
- Pemanggil terdekat: `catch_block()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:160`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:208` — `def parameters(c, opening, scope, properties_in=None)`
- Tingkat kecocokan: `name-match`

**473. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:165`
- Pemanggil terdekat: `catch_block()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:160`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**474. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:166`
- Pemanggil terdekat: `catch_block()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:160`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**475. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:172`
- Pemanggil terdekat: `is_accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:171`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**476. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:174`
- Pemanggil terdekat: `is_accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:171`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**477. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:185`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `name-match`

**478. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:185`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**479. `symbol()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:186`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:74` — `def symbol(c, name_index, kind, start, scope, modifiers=frozenset(), name=None)`
- Tingkat kecocokan: `name-match`

**480. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:188`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**481. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:189`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `name-match`

**482. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:190`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `name-match`

**483. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:191`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**484. `expression_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:193`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/declarations.py:326` — `def expression_end(c, i)`
- Tingkat kecocokan: `name-match`

**485. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:194`
- Pemanggil terdekat: `accessor()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:176`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**486. `tokens()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:204`
- Pemanggil terdekat: `lex()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:203`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/lexer.py:37` — `def tokens() -> list`
- Tingkat kecocokan: `name-match`

**487. `lex()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:207`
- Pemanggil terdekat: `parse()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:206`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:203` — `def lex(text)`
- Tingkat kecocokan: `same-file`

**488. `header()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:211`
- Pemanggil terdekat: `parse()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:206`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:16` — `def header(c)`
- Tingkat kecocokan: `same-file`

**489. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:211`
- Pemanggil terdekat: `parse()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:206`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `same-file`

**490. `run()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/parser.py:218`
- Pemanggil terdekat: `resolve()` (perkiraan: `source_navigator/parsers/kotlin/parser.py:216`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/resolver.py:466` — `def run()`
  - `source_navigator/output/builder.py:174` — `def run(config)`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/parsers/kotlin/references.py`

**491. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:64`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**492. `annotation()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:65`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:115` — `def annotation(c, i, scope)`
- Tingkat kecocokan: `same-file`

**493. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:65`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**494. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:67`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**495. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:71`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**496. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:71`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**497. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:72`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `same-file`

**498. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:78`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**499. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:80`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**500. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:83`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `same-file`

**501. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:83`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**502. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:87`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**503. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:87`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**504. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:88`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `same-file`

**505. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:93`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**506. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:93`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**507. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:94`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**508. `is_type_param()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:100`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/analyzer/scopes.py:26` — `def is_type_param(name)`
- Tingkat kecocokan: `name-match`

**509. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:102`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**510. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:103`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**511. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:105`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**512. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:106`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**513. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:107`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `same-file`

**514. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:109`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**515. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:110`
- Pemanggil terdekat: `parse_type()` (perkiraan: `source_navigator/parsers/kotlin/references.py:62`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `same-file`

**516. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:118`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**517. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:120`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**518. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:121`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**519. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:123`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**520. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:125`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**521. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:125`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**522. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:127`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**523. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:127`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**524. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:129`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `same-file`

**525. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:129`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**526. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:131`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**527. `walk()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:132`
- Pemanggil terdekat: `annotation()` (perkiraan: `source_navigator/parsers/kotlin/references.py:115`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**528. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:140`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**529. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:142`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**530. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:144`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**531. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:146`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**532. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:148`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**533. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:150`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**534. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:150`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**535. `cast_in_parentheses()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:151`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:181` — `@staticmethod def cast_in_parentheses(c, opening, close)`
- Tingkat kecocokan: `same-file`

**536. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:156`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**537. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:159`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**538. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:161`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `same-file`

**539. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:161`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**540. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:163`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**541. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:165`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**542. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:168`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `same-file`

**543. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:172`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**544. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:176`
- Pemanggil terdekat: `receiver_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:136`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**545. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:185`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**546. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:187`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**547. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:189`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**548. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:190`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**549. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:191`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**550. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:194`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**551. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:194`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**552. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:196`
- Pemanggil terdekat: `cast_in_parentheses()` (perkiraan: `source_navigator/parsers/kotlin/references.py:181`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**553. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:218`
- Pemanggil terdekat: `type_hint()` (perkiraan: `source_navigator/parsers/kotlin/references.py:198`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**554. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:220`
- Pemanggil terdekat: `type_hint()` (perkiraan: `source_navigator/parsers/kotlin/references.py:198`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**555. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:220`
- Pemanggil terdekat: `type_hint()` (perkiraan: `source_navigator/parsers/kotlin/references.py:198`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**556. `simple_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:222`
- Pemanggil terdekat: `type_hint()` (perkiraan: `source_navigator/parsers/kotlin/references.py:198`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:224` — `def simple_chain(c, start, end)`
- Tingkat kecocokan: `same-file`

**557. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:227`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**558. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:228`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `same-file`

**559. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:231`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**560. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:231`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**561. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:233`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**562. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:234`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `same-file`

**563. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:234`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**564. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:236`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**565. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:239`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**566. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:244`
- Pemanggil terdekat: `simple_chain()` (perkiraan: `source_navigator/parsers/kotlin/references.py:224`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**567. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:252`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**568. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:255`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**569. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:255`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**570. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:256`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**571. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:257`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `same-file`

**572. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:259`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**573. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:261`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `same-file`

**574. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:261`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**575. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:261`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**576. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:264`
- Pemanggil terdekat: `call_args()` (perkiraan: `source_navigator/parsers/kotlin/references.py:249`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**577. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:270`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**578. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:271`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**579. `is_infix()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:276`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:316` — `def is_infix(c, i)`
- Tingkat kecocokan: `same-file`

**580. `left_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:276`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:336` — `def left_operand(c, i)`
- Tingkat kecocokan: `same-file`

**581. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:277`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**582. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:277`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `same-file`

**583. `operand_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:278`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:330` — `@staticmethod def operand_end(c, i)`
- Tingkat kecocokan: `same-file`

**584. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:278`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `same-file`

**585. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:280`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `same-file`

**586. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:283`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**587. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:284`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**588. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:285`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**589. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:287`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**590. `generic_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:290`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:41` — `def generic_end(i)`
- Tingkat kecocokan: `same-file`

**591. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:291`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**592. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:294`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**593. `parse_type()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:295`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:62` — `def parse_type(c, i, scope, relation='TYPE_REFERENCE')`
- Tingkat kecocokan: `same-file`

**594. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:299`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**595. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:300`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**596. `call_args()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:300`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:249` — `def call_args(c, opening)`
- Tingkat kecocokan: `same-file`

**597. `is_header_brace()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:301`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:377` — `@staticmethod def is_header_brace(c, i)`
- Tingkat kecocokan: `same-file`

**598. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:301`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**599. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:302`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**600. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:303`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**601. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:304`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**602. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:306`
- Pemanggil terdekat: `name_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:268`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**603. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:314`
- Pemanggil terdekat: `ends_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:310`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**604. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:314`
- Pemanggil terdekat: `ends_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:310`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**605. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:321`
- Pemanggil terdekat: `is_infix()` (perkiraan: `source_navigator/parsers/kotlin/references.py:316`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**606. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:321`
- Pemanggil terdekat: `is_infix()` (perkiraan: `source_navigator/parsers/kotlin/references.py:316`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**607. `ends_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:322`
- Pemanggil terdekat: `is_infix()` (perkiraan: `source_navigator/parsers/kotlin/references.py:316`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:310` — `@staticmethod def ends_operand(c, i)`
- Tingkat kecocokan: `same-file`

**608. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:324`
- Pemanggil terdekat: `is_infix()` (perkiraan: `source_navigator/parsers/kotlin/references.py:316`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**609. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:326`
- Pemanggil terdekat: `is_infix()` (perkiraan: `source_navigator/parsers/kotlin/references.py:316`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**610. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:332`
- Pemanggil terdekat: `operand_end()` (perkiraan: `source_navigator/parsers/kotlin/references.py:330`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**611. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:332`
- Pemanggil terdekat: `operand_end()` (perkiraan: `source_navigator/parsers/kotlin/references.py:330`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**612. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:334`
- Pemanggil terdekat: `operand_end()` (perkiraan: `source_navigator/parsers/kotlin/references.py:330`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**613. `ends_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:339`
- Pemanggil terdekat: `left_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:336`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:310` — `@staticmethod def ends_operand(c, i)`
- Tingkat kecocokan: `same-file`

**614. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:339`
- Pemanggil terdekat: `left_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:336`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**615. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:343`
- Pemanggil terdekat: `left_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:336`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**616. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:344`
- Pemanggil terdekat: `left_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:336`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**617. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:347`
- Pemanggil terdekat: `left_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:336`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**618. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:349`
- Pemanggil terdekat: `left_operand()` (perkiraan: `source_navigator/parsers/kotlin/references.py:336`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `same-file`

**619. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:354`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**620. `left_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:360`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:336` — `def left_operand(c, i)`
- Tingkat kecocokan: `same-file`

**621. `operand_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:361`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:330` — `@staticmethod def operand_end(c, i)`
- Tingkat kecocokan: `same-file`

**622. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:361`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `same-file`

**623. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:363`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**624. `ends_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:364`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:310` — `@staticmethod def ends_operand(c, i)`
- Tingkat kecocokan: `same-file`

**625. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:364`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**626. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:365`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**627. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:365`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**628. `ends_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:366`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:310` — `@staticmethod def ends_operand(c, i)`
- Tingkat kecocokan: `same-file`

**629. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:367`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `same-file`

**630. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:369`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

**631. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:370`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**632. `ends_operand()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:371`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:310` — `@staticmethod def ends_operand(c, i)`
- Tingkat kecocokan: `same-file`

**633. `is_name()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:371`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:37` — `def is_name(i)`
- Tingkat kecocokan: `same-file`

**634. `operand_end()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:372`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:330` — `@staticmethod def operand_end(c, i)`
- Tingkat kecocokan: `same-file`

**635. `add_ref()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:373`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:58` — `def add_ref(token, name, relation, scope, chain=None, args=None)`
- Tingkat kecocokan: `same-file`

**636. `receiver_chain()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:373`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:136` — `def receiver_chain(c, i)`
- Tingkat kecocokan: `same-file`

**637. `type_hint()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:374`
- Pemanggil terdekat: `operator_use()` (perkiraan: `source_navigator/parsers/kotlin/references.py:352`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:198` — `def type_hint(c, start, end)`
- Tingkat kecocokan: `same-file`

**638. `text()`**

- Dipanggil pada: `source_navigator/parsers/kotlin/references.py:379`
- Pemanggil terdekat: `is_header_brace()` (perkiraan: `source_navigator/parsers/kotlin/references.py:377`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/references.py:31` — `def text(i)`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/scanner/discovery.py`

**639. `is_excluded()`**

- Dipanggil pada: `source_navigator/scanner/discovery.py:8`
- Pemanggil terdekat: `discover()` (perkiraan: `source_navigator/scanner/discovery.py:5`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/ignore.py:13` — `def is_excluded(rel: str) -> bool`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/scanner/filesystem.py`

**640. `walk()`**

- Dipanggil pada: `source_navigator/scanner/filesystem.py:25`
- Pemanggil terdekat: `take_snapshot()` (perkiraan: `source_navigator/scanner/filesystem.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/kotlin/parser.py:42` — `def walk(c, i, end, scope)`
- Tingkat kecocokan: `name-match`

**641. `is_within()`**

- Dipanggil pada: `source_navigator/scanner/filesystem.py:33`
- Pemanggil terdekat: `take_snapshot()` (perkiraan: `source_navigator/scanner/filesystem.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/paths.py:7` — `def is_within(child: Path, parent: Path) -> bool`
- Tingkat kecocokan: `name-match`

**642. `sha256_file()`**

- Dipanggil pada: `source_navigator/scanner/filesystem.py:40`
- Pemanggil terdekat: `take_snapshot()` (perkiraan: `source_navigator/scanner/filesystem.py:18`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/hashing.py:4` — `def sha256_file(path) -> str`
- Tingkat kecocokan: `name-match`

---

### `source_navigator/utils/cache.py`

**643. `get()`**

- Dipanggil pada: `source_navigator/utils/cache.py:18`
- Pemanggil terdekat: `default_dir()` (perkiraan: `source_navigator/utils/cache.py:17`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `same-file`

**644. `resolve()`**

- Dipanggil pada: `source_navigator/utils/cache.py:25`
- Pemanggil terdekat: `parser_fingerprint()` (perkiraan: `source_navigator/utils/cache.py:22`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**645. `_path()`**

- Dipanggil pada: `source_navigator/utils/cache.py:58`
- Pemanggil terdekat: `get()` (perkiraan: `source_navigator/utils/cache.py:54`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:50` — `def _path(rel: str, digest: str) -> Path`
- Tingkat kecocokan: `same-file`

**646. `_path()`**

- Dipanggil pada: `source_navigator/utils/cache.py:69`
- Pemanggil terdekat: `put()` (perkiraan: `source_navigator/utils/cache.py:66`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:50` — `def _path(rel: str, digest: str) -> Path`
- Tingkat kecocokan: `same-file`

---

### `source_navigator/utils/paths.py`

**647. `resolve()`**

- Dipanggil pada: `source_navigator/utils/paths.py:25`
- Pemanggil terdekat: `validate_paths()` (perkiraan: `source_navigator/utils/paths.py:21`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**648. `resolve()`**

- Dipanggil pada: `source_navigator/utils/paths.py:28`
- Pemanggil terdekat: `validate_paths()` (perkiraan: `source_navigator/utils/paths.py:21`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**649. `is_within()`**

- Dipanggil pada: `source_navigator/utils/paths.py:33`
- Pemanggil terdekat: `validate_paths()` (perkiraan: `source_navigator/utils/paths.py:21`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/paths.py:7` — `def is_within(child: Path, parent: Path) -> bool`
- Tingkat kecocokan: `same-file`

**650. `is_within()`**

- Dipanggil pada: `source_navigator/utils/paths.py:35`
- Pemanggil terdekat: `validate_paths()` (perkiraan: `source_navigator/utils/paths.py:21`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/paths.py:7` — `def is_within(child: Path, parent: Path) -> bool`
- Tingkat kecocokan: `same-file`

---

### `tests/conftest.py`

**651. `resolve()`**

- Dipanggil pada: `tests/conftest.py:6`
- Pemanggil terdekat: `<module>()` (perkiraan: `tests/conftest.py:1`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**652. `get_parser()`**

- Dipanggil pada: `tests/conftest.py:26`
- Pemanggil terdekat: `__init__()` (perkiraan: `tests/conftest.py:25`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/registry.py:4` — `def get_parser(language: str)`
- Tingkat kecocokan: `name-match`

**653. `parse()`**

- Dipanggil pada: `tests/conftest.py:27`
- Pemanggil terdekat: `__init__()` (perkiraan: `tests/conftest.py:25`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:15` — `@abstractmethod def parse(path: str, text: str)`
  - `source_navigator/parsers/kotlin/parser.py:206` — `def parse(path, text)`
- Tingkat kecocokan: `name-match`

**654. `resolve()`**

- Dipanggil pada: `tests/conftest.py:28`
- Pemanggil terdekat: `__init__()` (perkiraan: `tests/conftest.py:25`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/base.py:23` — `@abstractmethod def resolve(models: list)`
  - `source_navigator/parsers/kotlin/parser.py:216` — `def resolve(models)`
- Tingkat kecocokan: `name-match`

**655. `write()`**

- Dipanggil pada: `tests/conftest.py:54`
- Pemanggil terdekat: `project()` (perkiraan: `tests/conftest.py:53`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `same-file`

**656. `main()`**

- Dipanggil pada: `tests/conftest.py:63`
- Pemanggil terdekat: `cli()` (perkiraan: `tests/conftest.py:62`)
- Lokasi deklarasi yang cocok:
  - `examples/after/Login.kt:17` — `fun main()`
  - `examples/before/Login.kt:3` — `fun main()`
  - `source_navigator/cli.py:55` — `def main(argv=None)`
  - `tests/fixtures/shop/src/com/shop/ui/Screen.kt:43` — `fun main()`
- Tingkat kecocokan: `name-match`

---

### `tests/fixtures/shop/src/com/shop/data/Repository.kt`

**657. `find()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/data/Repository.kt:28`
- Pemanggil terdekat: `record()` (perkiraan: `tests/fixtures/shop/src/com/shop/data/Repository.kt:15`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:8` — `fun find(id: Int): T?`
- Tingkat kecocokan: `same-file-name-match`

**658. `record()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/data/Repository.kt:35`
- Pemanggil terdekat: `authenticate()` (perkiraan: `tests/fixtures/shop/src/com/shop/data/Repository.kt:33`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:15` — `fun record(message: String)`
- Tingkat kecocokan: `same-file-name-match`

**659. `find()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/data/Repository.kt:36`
- Pemanggil terdekat: `authenticate()` (perkiraan: `tests/fixtures/shop/src/com/shop/data/Repository.kt:33`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:8` — `fun find(id: Int): T?`
- Tingkat kecocokan: `same-file-name-match`

**660. `empty()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/data/Repository.kt:54`
- Pemanggil terdekat: `empty()` (perkiraan: `tests/fixtures/shop/src/com/shop/data/Repository.kt:49`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:49` — `fun empty(): UserRepository`
- Tingkat kecocokan: `same-file-name-match`

---

### `tests/fixtures/shop/src/com/shop/ui/Screen.kt`

**661. `get()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:11`
- Pemanggil terdekat: `badge()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:8`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**662. `authenticate()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:26`
- Pemanggil terdekat: `render()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:24`)
- Lokasi deklarasi yang cocok:
  - `examples/after/Login.kt:9` — `fun authenticate(user: String)`
  - `examples/before/Login.kt:1` — `fun authenticate(user: String)`
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:33` — `fun authenticate(id: Int): LoginResult`
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:40` — `fun authenticate(name: String): LoginResult`
- Tingkat kecocokan: `name-match`

**663. `authenticate()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:29`
- Pemanggil terdekat: `render()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:24`)
- Lokasi deklarasi yang cocok:
  - `examples/after/Login.kt:9` — `fun authenticate(user: String)`
  - `examples/before/Login.kt:1` — `fun authenticate(user: String)`
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:33` — `fun authenticate(id: Int): LoginResult`
  - `tests/fixtures/shop/src/com/shop/data/Repository.kt:40` — `fun authenticate(name: String): LoginResult`
- Tingkat kecocokan: `name-match`

**664. `badge()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:35`
- Pemanggil terdekat: `render()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:24`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/ui/Screen.kt:8` — `fun User.badge(): String = "$name ($score)"`
- Tingkat kecocokan: `same-file-name-match`

**665. `badge()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:37`
- Pemanggil terdekat: `render()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:24`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/ui/Screen.kt:8` — `fun User.badge(): String = "$name ($score)"`
- Tingkat kecocokan: `same-file-name-match`

**666. `display()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:38`
- Pemanggil terdekat: `render()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:24`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/model/Models.kt:10` — `fun display(): String`
- Tingkat kecocokan: `name-match`

**667. `render()`**

- Dipanggil pada: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:44`
- Pemanggil terdekat: `main()` (perkiraan: `tests/fixtures/shop/src/com/shop/ui/Screen.kt:43`)
- Lokasi deklarasi yang cocok:
  - `tests/fixtures/shop/src/com/shop/ui/Screen.kt:24` — `fun render(role: Role = Role.GUEST): String`
- Tingkat kecocokan: `same-file-name-match`

---

### `tests/test_annotations.py`

**668. `write()`**

- Dipanggil pada: `tests/test_annotations.py:20`
- Pemanggil terdekat: `annotated()` (perkiraan: `tests/test_annotations.py:19`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**669. `cli()`**

- Dipanggil pada: `tests/test_annotations.py:21`
- Pemanggil terdekat: `annotated()` (perkiraan: `tests/test_annotations.py:19`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**670. `annotated()`**

- Dipanggil pada: `tests/test_annotations.py:26`
- Pemanggil terdekat: `test_placement_and_reversibility()` (perkiraan: `tests/test_annotations.py:25`)
- Lokasi deklarasi yang cocok:
  - `tests/test_annotations.py:19` — `def annotated(tmp_path, cli, text, name='Main.kt')`
- Tingkat kecocokan: `same-file`

**671. `get_parser()`**

- Dipanggil pada: `tests/test_annotations.py:31`
- Pemanggil terdekat: `test_placement_and_reversibility()` (perkiraan: `tests/test_annotations.py:25`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/registry.py:4` — `def get_parser(language: str)`
- Tingkat kecocokan: `name-match`

**672. `strip_navigation()`**

- Dipanggil pada: `tests/test_annotations.py:31`
- Pemanggil terdekat: `test_placement_and_reversibility()` (perkiraan: `tests/test_annotations.py:25`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:5` — `def strip_navigation(text, parser)`
- Tingkat kecocokan: `name-match`

**673. `annotated()`**

- Dipanggil pada: `tests/test_annotations.py:36`
- Pemanggil terdekat: `test_crlf_bom_and_no_final_newline()` (perkiraan: `tests/test_annotations.py:34`)
- Lokasi deklarasi yang cocok:
  - `tests/test_annotations.py:19` — `def annotated(tmp_path, cli, text, name='Main.kt')`
- Tingkat kecocokan: `same-file`

**674. `get_parser()`**

- Dipanggil pada: `tests/test_annotations.py:39`
- Pemanggil terdekat: `test_crlf_bom_and_no_final_newline()` (perkiraan: `tests/test_annotations.py:34`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/registry.py:4` — `def get_parser(language: str)`
- Tingkat kecocokan: `name-match`

**675. `strip_navigation()`**

- Dipanggil pada: `tests/test_annotations.py:39`
- Pemanggil terdekat: `test_crlf_bom_and_no_final_newline()` (perkiraan: `tests/test_annotations.py:34`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:5` — `def strip_navigation(text, parser)`
- Tingkat kecocokan: `name-match`

**676. `get_parser()`**

- Dipanggil pada: `tests/test_annotations.py:44`
- Pemanggil terdekat: `test_marker_inside_raw_string_is_not_removed()` (perkiraan: `tests/test_annotations.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/parsers/registry.py:4` — `def get_parser(language: str)`
- Tingkat kecocokan: `name-match`

**677. `strip_navigation()`**

- Dipanggil pada: `tests/test_annotations.py:44`
- Pemanggil terdekat: `test_marker_inside_raw_string_is_not_removed()` (perkiraan: `tests/test_annotations.py:42`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/annotator/insertion.py:5` — `def strip_navigation(text, parser)`
- Tingkat kecocokan: `name-match`

**678. `annotated()`**

- Dipanggil pada: `tests/test_annotations.py:48`
- Pemanggil terdekat: `test_running_twice_does_not_duplicate()` (perkiraan: `tests/test_annotations.py:47`)
- Lokasi deklarasi yang cocok:
  - `tests/test_annotations.py:19` — `def annotated(tmp_path, cli, text, name='Main.kt')`
- Tingkat kecocokan: `same-file`

**679. `cli()`**

- Dipanggil pada: `tests/test_annotations.py:49`
- Pemanggil terdekat: `test_running_twice_does_not_duplicate()` (perkiraan: `tests/test_annotations.py:47`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**680. `annotated()`**

- Dipanggil pada: `tests/test_annotations.py:56`
- Pemanggil terdekat: `test_block_goes_above_annotations_of_the_declaration()` (perkiraan: `tests/test_annotations.py:54`)
- Lokasi deklarasi yang cocok:
  - `tests/test_annotations.py:19` — `def annotated(tmp_path, cli, text, name='Main.kt')`
- Tingkat kecocokan: `same-file`

---

### `tests/test_backup.py`

**681. `cli()`**

- Dipanggil pada: `tests/test_backup.py:17`
- Pemanggil terdekat: `test_backups_are_numbered_and_never_removed()` (perkiraan: `tests/test_backup.py:15`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**682. `outputs()`**

- Dipanggil pada: `tests/test_backup.py:18`
- Pemanggil terdekat: `test_backups_are_numbered_and_never_removed()` (perkiraan: `tests/test_backup.py:15`)
- Lokasi deklarasi yang cocok:
  - `tests/test_backup.py:11` — `def outputs(project)`
- Tingkat kecocokan: `same-file`

**683. `cli()`**

- Dipanggil pada: `tests/test_backup.py:26`
- Pemanggil terdekat: `test_foreign_output_needs_force_and_is_backed_up()` (perkiraan: `tests/test_backup.py:22`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**684. `cli()`**

- Dipanggil pada: `tests/test_backup.py:27`
- Pemanggil terdekat: `test_foreign_output_needs_force_and_is_backed_up()` (perkiraan: `tests/test_backup.py:22`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**685. `read_text()`**

- Dipanggil pada: `tests/test_backup.py:28`
- Pemanggil terdekat: `test_foreign_output_needs_force_and_is_backed_up()` (perkiraan: `tests/test_backup.py:22`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `name-match`

**686. `cli()`**

- Dipanggil pada: `tests/test_backup.py:32`
- Pemanggil terdekat: `test_rollback_when_installation_fails()` (perkiraan: `tests/test_backup.py:31`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**687. `tree()`**

- Dipanggil pada: `tests/test_backup.py:33`
- Pemanggil terdekat: `test_rollback_when_installation_fails()` (perkiraan: `tests/test_backup.py:31`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**688. `cli()`**

- Dipanggil pada: `tests/test_backup.py:42`
- Pemanggil terdekat: `test_rollback_when_installation_fails()` (perkiraan: `tests/test_backup.py:31`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**689. `tree()`**

- Dipanggil pada: `tests/test_backup.py:43`
- Pemanggil terdekat: `test_rollback_when_installation_fails()` (perkiraan: `tests/test_backup.py:31`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**690. `outputs()`**

- Dipanggil pada: `tests/test_backup.py:44`
- Pemanggil terdekat: `test_rollback_when_installation_fails()` (perkiraan: `tests/test_backup.py:31`)
- Lokasi deklarasi yang cocok:
  - `tests/test_backup.py:11` — `def outputs(project)`
- Tingkat kecocokan: `same-file`

**691. `cli()`**

- Dipanggil pada: `tests/test_backup.py:48`
- Pemanggil terdekat: `test_backup_rename_failure_keeps_target()` (perkiraan: `tests/test_backup.py:47`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**692. `cli()`**

- Dipanggil pada: `tests/test_backup.py:54`
- Pemanggil terdekat: `test_backup_rename_failure_keeps_target()` (perkiraan: `tests/test_backup.py:47`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**693. `outputs()`**

- Dipanggil pada: `tests/test_backup.py:55`
- Pemanggil terdekat: `test_backup_rename_failure_keeps_target()` (perkiraan: `tests/test_backup.py:47`)
- Lokasi deklarasi yang cocok:
  - `tests/test_backup.py:11` — `def outputs(project)`
- Tingkat kecocokan: `same-file`

**694. `cli()`**

- Dipanggil pada: `tests/test_backup.py:64`
- Pemanggil terdekat: `test_copy_failure_leaves_everything_intact()` (perkiraan: `tests/test_backup.py:63`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**695. `tree()`**

- Dipanggil pada: `tests/test_backup.py:65`
- Pemanggil terdekat: `test_copy_failure_leaves_everything_intact()` (perkiraan: `tests/test_backup.py:63`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**696. `cli()`**

- Dipanggil pada: `tests/test_backup.py:71`
- Pemanggil terdekat: `test_copy_failure_leaves_everything_intact()` (perkiraan: `tests/test_backup.py:63`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**697. `tree()`**

- Dipanggil pada: `tests/test_backup.py:72`
- Pemanggil terdekat: `test_copy_failure_leaves_everything_intact()` (perkiraan: `tests/test_backup.py:63`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**698. `tree()`**

- Dipanggil pada: `tests/test_backup.py:73`
- Pemanggil terdekat: `test_copy_failure_leaves_everything_intact()` (perkiraan: `tests/test_backup.py:63`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**699. `outputs()`**

- Dipanggil pada: `tests/test_backup.py:74`
- Pemanggil terdekat: `test_copy_failure_leaves_everything_intact()` (perkiraan: `tests/test_backup.py:63`)
- Lokasi deklarasi yang cocok:
  - `tests/test_backup.py:11` — `def outputs(project)`
- Tingkat kecocokan: `same-file`

**700. `cli()`**

- Dipanggil pada: `tests/test_backup.py:78`
- Pemanggil terdekat: `test_interrupt_between_the_two_renames()` (perkiraan: `tests/test_backup.py:77`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**701. `cli()`**

- Dipanggil pada: `tests/test_backup.py:87`
- Pemanggil terdekat: `test_interrupt_between_the_two_renames()` (perkiraan: `tests/test_backup.py:77`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**702. `outputs()`**

- Dipanggil pada: `tests/test_backup.py:88`
- Pemanggil terdekat: `test_interrupt_between_the_two_renames()` (perkiraan: `tests/test_backup.py:77`)
- Lokasi deklarasi yang cocok:
  - `tests/test_backup.py:11` — `def outputs(project)`
- Tingkat kecocokan: `same-file`

---

### `tests/test_cache.py`

**703. `read_text()`**

- Dipanggil pada: `tests/test_cache.py:13`
- Pemanggil terdekat: `report()` (perkiraan: `tests/test_cache.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `name-match`

**704. `cli()`**

- Dipanggil pada: `tests/test_cache.py:17`
- Pemanggil terdekat: `test_cache_hits_and_gives_identical_output()` (perkiraan: `tests/test_cache.py:16`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**705. `default_dir()`**

- Dipanggil pada: `tests/test_cache.py:18`
- Pemanggil terdekat: `test_cache_hits_and_gives_identical_output()` (perkiraan: `tests/test_cache.py:16`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:17` — `def default_dir() -> Path`
- Tingkat kecocokan: `name-match`

**706. `cli()`**

- Dipanggil pada: `tests/test_cache.py:19`
- Pemanggil terdekat: `test_cache_hits_and_gives_identical_output()` (perkiraan: `tests/test_cache.py:16`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**707. `report()`**

- Dipanggil pada: `tests/test_cache.py:21`
- Pemanggil terdekat: `test_cache_hits_and_gives_identical_output()` (perkiraan: `tests/test_cache.py:16`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cache.py:12` — `def report(root)`
- Tingkat kecocokan: `same-file`

**708. `cli()`**

- Dipanggil pada: `tests/test_cache.py:25`
- Pemanggil terdekat: `test_changed_file_is_a_cache_miss()` (perkiraan: `tests/test_cache.py:24`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**709. `cli()`**

- Dipanggil pada: `tests/test_cache.py:27`
- Pemanggil terdekat: `test_changed_file_is_a_cache_miss()` (perkiraan: `tests/test_cache.py:24`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**710. `report()`**

- Dipanggil pada: `tests/test_cache.py:28`
- Pemanggil terdekat: `test_changed_file_is_a_cache_miss()` (perkiraan: `tests/test_cache.py:24`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cache.py:12` — `def report(root)`
- Tingkat kecocokan: `same-file`

**711. `put()`**

- Dipanggil pada: `tests/test_cache.py:33`
- Pemanggil terdekat: `test_cache_key_includes_parser_fingerprint()` (perkiraan: `tests/test_cache.py:31`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:66` — `def put(rel, digest, model)`
- Tingkat kecocokan: `name-match`

**712. `get()`**

- Dipanggil pada: `tests/test_cache.py:34`
- Pemanggil terdekat: `test_cache_key_includes_parser_fingerprint()` (perkiraan: `tests/test_cache.py:31`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**713. `get()`**

- Dipanggil pada: `tests/test_cache.py:35`
- Pemanggil terdekat: `test_cache_key_includes_parser_fingerprint()` (perkiraan: `tests/test_cache.py:31`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/utils/cache.py:54` — `def get(rel, digest)`
- Tingkat kecocokan: `name-match`

**714. `cli()`**

- Dipanggil pada: `tests/test_cache.py:40`
- Pemanggil terdekat: `test_corrupt_entry_is_ignored_and_dry_run_writes_no_cache()` (perkiraan: `tests/test_cache.py:38`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**715. `cli()`**

- Dipanggil pada: `tests/test_cache.py:42`
- Pemanggil terdekat: `test_corrupt_entry_is_ignored_and_dry_run_writes_no_cache()` (perkiraan: `tests/test_cache.py:38`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**716. `cli()`**

- Dipanggil pada: `tests/test_cache.py:45`
- Pemanggil terdekat: `test_corrupt_entry_is_ignored_and_dry_run_writes_no_cache()` (perkiraan: `tests/test_cache.py:38`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**717. `cli()`**

- Dipanggil pada: `tests/test_cache.py:58`
- Pemanggil terdekat: `test_sigterm_cleans_up_and_keeps_output()` (perkiraan: `tests/test_cache.py:57`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**718. `cli()`**

- Dipanggil pada: `tests/test_cache.py:67`
- Pemanggil terdekat: `test_sigterm_cleans_up_and_keeps_output()` (perkiraan: `tests/test_cache.py:57`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

---

### `tests/test_integrity.py`

**719. `tree()`**

- Dipanggil pada: `tests/test_integrity.py:10`
- Pemanggil terdekat: `test_source_untouched_and_all_files_copied()` (perkiraan: `tests/test_integrity.py:9`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**720. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:11`
- Pemanggil terdekat: `test_source_untouched_and_all_files_copied()` (perkiraan: `tests/test_integrity.py:9`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**721. `tree()`**

- Dipanggil pada: `tests/test_integrity.py:13`
- Pemanggil terdekat: `test_source_untouched_and_all_files_copied()` (perkiraan: `tests/test_integrity.py:9`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**722. `tree()`**

- Dipanggil pada: `tests/test_integrity.py:14`
- Pemanggil terdekat: `test_source_untouched_and_all_files_copied()` (perkiraan: `tests/test_integrity.py:9`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**723. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:24`
- Pemanggil terdekat: `test_dangerous_output_paths_are_refused()` (perkiraan: `tests/test_integrity.py:23`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**724. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:35`
- Pemanggil terdekat: `test_source_changed_during_run_fails()` (perkiraan: `tests/test_integrity.py:27`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**725. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:40`
- Pemanggil terdekat: `test_dry_run_writes_nothing()` (perkiraan: `tests/test_integrity.py:39`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**726. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:45`
- Pemanggil terdekat: `test_report_only_and_no_annotations()` (perkiraan: `tests/test_integrity.py:44`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**727. `tree()`**

- Dipanggil pada: `tests/test_integrity.py:46`
- Pemanggil terdekat: `test_report_only_and_no_annotations()` (perkiraan: `tests/test_integrity.py:44`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:20` — `def tree(root)`
- Tingkat kecocokan: `name-match`

**728. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:47`
- Pemanggil terdekat: `test_report_only_and_no_annotations()` (perkiraan: `tests/test_integrity.py:44`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**729. `write()`**

- Dipanggil pada: `tests/test_integrity.py:52`
- Pemanggil terdekat: `test_bad_file_is_reported_and_copied_unchanged()` (perkiraan: `tests/test_integrity.py:51`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**730. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:53`
- Pemanggil terdekat: `test_bad_file_is_reported_and_copied_unchanged()` (perkiraan: `tests/test_integrity.py:51`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**731. `read_text()`**

- Dipanggil pada: `tests/test_integrity.py:55`
- Pemanggil terdekat: `test_bad_file_is_reported_and_copied_unchanged()` (perkiraan: `tests/test_integrity.py:51`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `name-match`

**732. `read_text()`**

- Dipanggil pada: `tests/test_integrity.py:56`
- Pemanggil terdekat: `test_bad_file_is_reported_and_copied_unchanged()` (perkiraan: `tests/test_integrity.py:51`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:43` — `def read_text(path)`
- Tingkat kecocokan: `name-match`

**733. `write()`**

- Dipanggil pada: `tests/test_integrity.py:61`
- Pemanggil terdekat: `test_no_analyzable_files_is_an_analysis_error()` (perkiraan: `tests/test_integrity.py:60`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**734. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:62`
- Pemanggil terdekat: `test_no_analyzable_files_is_an_analysis_error()` (perkiraan: `tests/test_integrity.py:60`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

**735. `cli()`**

- Dipanggil pada: `tests/test_integrity.py:67`
- Pemanggil terdekat: `test_user_file_with_report_name_is_protected()` (perkiraan: `tests/test_integrity.py:65`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

---

### `tests/test_kotlin_parser.py`

**736. `analyze()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:7`
- Pemanggil terdekat: `kinds()` (perkiraan: `tests/test_kotlin_parser.py:6`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**737. `kinds()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:35`
- Pemanggil terdekat: `test_declaration_kinds()` (perkiraan: `tests/test_kotlin_parser.py:10`)
- Lokasi deklarasi yang cocok:
  - `tests/test_kotlin_parser.py:6` — `def kinds(analyze, source)`
- Tingkat kecocokan: `same-file`

**738. `analyze()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:39`
- Pemanggil terdekat: `test_names_in_strings_and_comments_are_not_references()` (perkiraan: `tests/test_kotlin_parser.py:38`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**739. `uses()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:48`
- Pemanggil terdekat: `test_names_in_strings_and_comments_are_not_references()` (perkiraan: `tests/test_kotlin_parser.py:38`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**740. `analyze()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:52`
- Pemanggil terdekat: `test_template_expressions_are_references()` (perkiraan: `tests/test_kotlin_parser.py:51`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**741. `uses()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:53`
- Pemanggil terdekat: `test_template_expressions_are_references()` (perkiraan: `tests/test_kotlin_parser.py:51`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**742. `analyze()`**

- Dipanggil pada: `tests/test_kotlin_parser.py:59`
- Pemanggil terdekat: `test_malformed_source_is_rejected()` (perkiraan: `tests/test_kotlin_parser.py:57`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

---

### `tests/test_resolver.py`

**743. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:2`
- Pemanggil terdekat: `test_simple_function_and_unused()` (perkiraan: `tests/test_resolver.py:1`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**744. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:3`
- Pemanggil terdekat: `test_simple_function_and_unused()` (perkiraan: `tests/test_resolver.py:1`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**745. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:4`
- Pemanggil terdekat: `test_simple_function_and_unused()` (perkiraan: `tests/test_resolver.py:1`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**746. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:8`
- Pemanggil terdekat: `test_overloads_by_type_and_count()` (perkiraan: `tests/test_resolver.py:7`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**747. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:17`
- Pemanggil terdekat: `test_overloads_by_type_and_count()` (perkiraan: `tests/test_resolver.py:7`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**748. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:21`
- Pemanggil terdekat: `test_ambiguous_overload_is_not_guessed()` (perkiraan: `tests/test_resolver.py:20`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**749. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:22`
- Pemanggil terdekat: `test_ambiguous_overload_is_not_guessed()` (perkiraan: `tests/test_resolver.py:20`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**750. `status()`**

- Dipanggil pada: `tests/test_resolver.py:23`
- Pemanggil terdekat: `test_ambiguous_overload_is_not_guessed()` (perkiraan: `tests/test_resolver.py:20`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**751. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:27`
- Pemanggil terdekat: `test_unknown_receiver_is_ambiguous()` (perkiraan: `tests/test_resolver.py:26`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**752. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:28`
- Pemanggil terdekat: `test_unknown_receiver_is_ambiguous()` (perkiraan: `tests/test_resolver.py:26`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**753. `status()`**

- Dipanggil pada: `tests/test_resolver.py:29`
- Pemanggil terdekat: `test_unknown_receiver_is_ambiguous()` (perkiraan: `tests/test_resolver.py:26`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**754. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:33`
- Pemanggil terdekat: `test_call_to_undeclared_function_is_a_library_value()` (perkiraan: `tests/test_resolver.py:32`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**755. `status()`**

- Dipanggil pada: `tests/test_resolver.py:34`
- Pemanggil terdekat: `test_call_to_undeclared_function_is_a_library_value()` (perkiraan: `tests/test_resolver.py:32`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**756. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:38`
- Pemanggil terdekat: `test_nested_class_companion_and_enum()` (perkiraan: `tests/test_resolver.py:37`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**757. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:49`
- Pemanggil terdekat: `test_nested_class_companion_and_enum()` (perkiraan: `tests/test_resolver.py:37`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**758. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:50`
- Pemanggil terdekat: `test_nested_class_companion_and_enum()` (perkiraan: `tests/test_resolver.py:37`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**759. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:51`
- Pemanggil terdekat: `test_nested_class_companion_and_enum()` (perkiraan: `tests/test_resolver.py:37`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**760. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:55`
- Pemanggil terdekat: `test_interface_inheritance_override_and_constructors()` (perkiraan: `tests/test_resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**761. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:68`
- Pemanggil terdekat: `test_interface_inheritance_override_and_constructors()` (perkiraan: `tests/test_resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**762. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:69`
- Pemanggil terdekat: `test_interface_inheritance_override_and_constructors()` (perkiraan: `tests/test_resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**763. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:70`
- Pemanggil terdekat: `test_interface_inheritance_override_and_constructors()` (perkiraan: `tests/test_resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**764. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:71`
- Pemanggil terdekat: `test_interface_inheritance_override_and_constructors()` (perkiraan: `tests/test_resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**765. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:72`
- Pemanggil terdekat: `test_interface_inheritance_override_and_constructors()` (perkiraan: `tests/test_resolver.py:54`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**766. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:76`
- Pemanggil terdekat: `test_extensions_generics_lambdas_references_multiline()` (perkiraan: `tests/test_resolver.py:75`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**767. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:92`
- Pemanggil terdekat: `test_extensions_generics_lambdas_references_multiline()` (perkiraan: `tests/test_resolver.py:75`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**768. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:93`
- Pemanggil terdekat: `test_extensions_generics_lambdas_references_multiline()` (perkiraan: `tests/test_resolver.py:75`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**769. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:94`
- Pemanggil terdekat: `test_extensions_generics_lambdas_references_multiline()` (perkiraan: `tests/test_resolver.py:75`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**770. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:95`
- Pemanggil terdekat: `test_extensions_generics_lambdas_references_multiline()` (perkiraan: `tests/test_resolver.py:75`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**771. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:99`
- Pemanggil terdekat: `test_same_name_in_packages_and_alias_import()` (perkiraan: `tests/test_resolver.py:98`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**772. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:111`
- Pemanggil terdekat: `test_external_import_shadows_nothing()` (perkiraan: `tests/test_resolver.py:110`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**773. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:113`
- Pemanggil terdekat: `test_external_import_shadows_nothing()` (perkiraan: `tests/test_resolver.py:110`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**774. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:117`
- Pemanggil terdekat: `test_local_variable_shadows_property()` (perkiraan: `tests/test_resolver.py:116`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**775. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:118`
- Pemanggil terdekat: `test_local_variable_shadows_property()` (perkiraan: `tests/test_resolver.py:116`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**776. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:122`
- Pemanggil terdekat: `test_stable_ids_ignore_line_numbers()` (perkiraan: `tests/test_resolver.py:121`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**777. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:123`
- Pemanggil terdekat: `test_stable_ids_ignore_line_numbers()` (perkiraan: `tests/test_resolver.py:121`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**778. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:127`
- Pemanggil terdekat: `test_implicit_this_extension_inside_class()` (perkiraan: `tests/test_resolver.py:126`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**779. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:128`
- Pemanggil terdekat: `test_implicit_this_extension_inside_class()` (perkiraan: `tests/test_resolver.py:126`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**780. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:132`
- Pemanggil terdekat: `test_expect_actual_prefers_expect_and_finds_actual_only_members()` (perkiraan: `tests/test_resolver.py:131`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**781. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:137`
- Pemanggil terdekat: `test_expect_actual_prefers_expect_and_finds_actual_only_members()` (perkiraan: `tests/test_resolver.py:131`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**782. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:138`
- Pemanggil terdekat: `test_expect_actual_prefers_expect_and_finds_actual_only_members()` (perkiraan: `tests/test_resolver.py:131`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**783. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:142`
- Pemanggil terdekat: `test_expect_actual_overloads_are_matched_per_signature()` (perkiraan: `tests/test_resolver.py:141`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**784. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:147`
- Pemanggil terdekat: `test_expect_actual_overloads_are_matched_per_signature()` (perkiraan: `tests/test_resolver.py:141`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**785. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:151`
- Pemanggil terdekat: `test_infix_calls()` (perkiraan: `tests/test_resolver.py:150`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**786. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:160`
- Pemanggil terdekat: `test_infix_calls()` (perkiraan: `tests/test_resolver.py:150`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**787. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:161`
- Pemanggil terdekat: `test_infix_calls()` (perkiraan: `tests/test_resolver.py:150`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**788. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:165`
- Pemanggil terdekat: `test_operators()` (perkiraan: `tests/test_resolver.py:164`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**789. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:182`
- Pemanggil terdekat: `test_operators()` (perkiraan: `tests/test_resolver.py:164`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**790. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:183`
- Pemanggil terdekat: `test_operators()` (perkiraan: `tests/test_resolver.py:164`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**791. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:184`
- Pemanggil terdekat: `test_operators()` (perkiraan: `tests/test_resolver.py:164`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**792. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:185`
- Pemanggil terdekat: `test_operators()` (perkiraan: `tests/test_resolver.py:164`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**793. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:186`
- Pemanggil terdekat: `test_operators()` (perkiraan: `tests/test_resolver.py:164`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**794. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:190`
- Pemanggil terdekat: `test_lambda_parameter_and_it_types()` (perkiraan: `tests/test_resolver.py:189`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**795. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:202`
- Pemanggil terdekat: `test_lambda_parameter_and_it_types()` (perkiraan: `tests/test_resolver.py:189`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**796. `status()`**

- Dipanggil pada: `tests/test_resolver.py:203`
- Pemanggil terdekat: `test_lambda_parameter_and_it_types()` (perkiraan: `tests/test_resolver.py:189`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**797. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:207`
- Pemanggil terdekat: `test_generic_and_collection_results()` (perkiraan: `tests/test_resolver.py:206`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**798. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:220`
- Pemanggil terdekat: `test_generic_and_collection_results()` (perkiraan: `tests/test_resolver.py:206`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**799. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:224`
- Pemanggil terdekat: `test_infix_respects_precedence_and_aliases()` (perkiraan: `tests/test_resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**800. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:233`
- Pemanggil terdekat: `test_infix_respects_precedence_and_aliases()` (perkiraan: `tests/test_resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**801. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:234`
- Pemanggil terdekat: `test_infix_respects_precedence_and_aliases()` (perkiraan: `tests/test_resolver.py:223`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**802. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:238`
- Pemanggil terdekat: `test_use_let_and_conversions_keep_types()` (perkiraan: `tests/test_resolver.py:237`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**803. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:250`
- Pemanggil terdekat: `test_use_let_and_conversions_keep_types()` (perkiraan: `tests/test_resolver.py:237`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**804. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:251`
- Pemanggil terdekat: `test_use_let_and_conversions_keep_types()` (perkiraan: `tests/test_resolver.py:237`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**805. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:255`
- Pemanggil terdekat: `test_library_receivers_are_external_not_ambiguous()` (perkiraan: `tests/test_resolver.py:254`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**806. `status()`**

- Dipanggil pada: `tests/test_resolver.py:260`
- Pemanggil terdekat: `test_library_receivers_are_external_not_ambiguous()` (perkiraan: `tests/test_resolver.py:254`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**807. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:264`
- Pemanggil terdekat: `test_generics_over_project_types_stay_ambiguous()` (perkiraan: `tests/test_resolver.py:263`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**808. `status()`**

- Dipanggil pada: `tests/test_resolver.py:271`
- Pemanggil terdekat: `test_generics_over_project_types_stay_ambiguous()` (perkiraan: `tests/test_resolver.py:263`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**809. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:275`
- Pemanggil terdekat: `test_smart_cast_from_is_check()` (perkiraan: `tests/test_resolver.py:274`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**810. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:281`
- Pemanggil terdekat: `test_smart_cast_from_is_check()` (perkiraan: `tests/test_resolver.py:274`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**811. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:285`
- Pemanggil terdekat: `test_argument_type_from_call_chain()` (perkiraan: `tests/test_resolver.py:284`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**812. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:292`
- Pemanggil terdekat: `test_argument_type_from_call_chain()` (perkiraan: `tests/test_resolver.py:284`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**813. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:296`
- Pemanggil terdekat: `test_extension_on_int_needs_exact_type()` (perkiraan: `tests/test_resolver.py:295`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**814. `uses()`**

- Dipanggil pada: `tests/test_resolver.py:302`
- Pemanggil terdekat: `test_extension_on_int_needs_exact_type()` (perkiraan: `tests/test_resolver.py:295`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:30` — `def uses(name, relation=None)`
- Tingkat kecocokan: `name-match`

**815. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:306`
- Pemanggil terdekat: `test_this_inside_a_receiver_lambda_is_not_the_outer_class()` (perkiraan: `tests/test_resolver.py:305`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**816. `status()`**

- Dipanggil pada: `tests/test_resolver.py:317`
- Pemanggil terdekat: `test_this_inside_a_receiver_lambda_is_not_the_outer_class()` (perkiraan: `tests/test_resolver.py:305`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

**817. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:318`
- Pemanggil terdekat: `test_this_inside_a_receiver_lambda_is_not_the_outer_class()` (perkiraan: `tests/test_resolver.py:305`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**818. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:322`
- Pemanggil terdekat: `test_for_loop_variable_types()` (perkiraan: `tests/test_resolver.py:321`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**819. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:331`
- Pemanggil terdekat: `test_for_loop_variable_types()` (perkiraan: `tests/test_resolver.py:321`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**820. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:335`
- Pemanggil terdekat: `test_initializer_forms()` (perkiraan: `tests/test_resolver.py:334`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**821. `targets()`**

- Dipanggil pada: `tests/test_resolver.py:347`
- Pemanggil terdekat: `test_initializer_forms()` (perkiraan: `tests/test_resolver.py:334`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:34` — `def targets(name)`
- Tingkat kecocokan: `name-match`

**822. `analyze()`**

- Dipanggil pada: `tests/test_resolver.py:351`
- Pemanggil terdekat: `test_heads_declared_nowhere_are_library_values()` (perkiraan: `tests/test_resolver.py:350`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**823. `status()`**

- Dipanggil pada: `tests/test_resolver.py:358`
- Pemanggil terdekat: `test_heads_declared_nowhere_are_library_values()` (perkiraan: `tests/test_resolver.py:350`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:38` — `def status(name)`
- Tingkat kecocokan: `name-match`

---

### `tests/test_scanner.py`

**824. `write()`**

- Dipanggil pada: `tests/test_scanner.py:13`
- Pemanggil terdekat: `test_discovery_and_excludes()` (perkiraan: `tests/test_scanner.py:12`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**825. `take_snapshot()`**

- Dipanggil pada: `tests/test_scanner.py:14`
- Pemanggil terdekat: `test_discovery_and_excludes()` (perkiraan: `tests/test_scanner.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/filesystem.py:18` — `def take_snapshot(root: Path) -> Snapshot`
- Tingkat kecocokan: `name-match`

**826. `discover()`**

- Dipanggil pada: `tests/test_scanner.py:15`
- Pemanggil terdekat: `test_discovery_and_excludes()` (perkiraan: `tests/test_scanner.py:12`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/discovery.py:5` — `def discover(snap: Snapshot, extensions, analysis_filter: AnalysisFilter) -> list`
- Tingkat kecocokan: `name-match`

**827. `write()`**

- Dipanggil pada: `tests/test_scanner.py:21`
- Pemanggil terdekat: `test_symlinks_escaping_the_source_are_skipped()` (perkiraan: `tests/test_scanner.py:20`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**828. `take_snapshot()`**

- Dipanggil pada: `tests/test_scanner.py:25`
- Pemanggil terdekat: `test_symlinks_escaping_the_source_are_skipped()` (perkiraan: `tests/test_scanner.py:20`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/scanner/filesystem.py:18` — `def take_snapshot(root: Path) -> Snapshot`
- Tingkat kecocokan: `name-match`

**829. `analyze()`**

- Dipanggil pada: `tests/test_scanner.py:31`
- Pemanggil terdekat: `test_large_file()` (perkiraan: `tests/test_scanner.py:29`)
- Lokasi deklarasi yang cocok:
  - `source_navigator/output/builder.py:66` — `def analyze(root, snap, config, parser)`
  - `tests/conftest.py:48` — `@pytest.fixture def analyze()`
- Tingkat kecocokan: `name-match`

**830. `write()`**

- Dipanggil pada: `tests/test_scanner.py:37`
- Pemanggil terdekat: `test_thousands_of_files()` (perkiraan: `tests/test_scanner.py:35`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:12` — `def write(root, files)`
- Tingkat kecocokan: `name-match`

**831. `cli()`**

- Dipanggil pada: `tests/test_scanner.py:38`
- Pemanggil terdekat: `test_thousands_of_files()` (perkiraan: `tests/test_scanner.py:35`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:62` — `@pytest.fixture def cli()`
- Tingkat kecocokan: `name-match`

---

## Cara membaca hasil

1. **Dipanggil pada** adalah lokasi baris pemanggilan fungsi.
2. **Lokasi deklarasi** adalah lokasi fungsi didefinisikan.
3. Jika ada lebih dari satu kandidat deklarasi, nama fungsi tersebut ditemukan di beberapa lokasi; belum tentu semuanya target yang benar.
4. **Pemanggil terdekat** pada Kotlin/Java/JS/PHP/C hanya perkiraan berdasarkan urutan deklarasi, bukan bukti scope pemanggil.

## Batasan analisis

- Pemanggilan Kotlin/Java/JS/PHP/C adalah kandidat berdasarkan nama, bukan resolusi compiler.
- Overload atau nama fungsi yang sama dapat menghasilkan beberapa target.
- Pemanggilan melalui reflection, dependency injection, function reference, callback, atau dispatch dinamis mungkin tidak terdeteksi.
- Caller pada bahasa non-Python diperkirakan dari deklarasi fungsi terdekat sebelumnya.
- Pemanggilan fungsi yang ditulis melalui reference seperti `::namaFungsi`, reflection, callback, atau dependency injection bisa tidak terdeteksi.
- Untuk kepastian target Kotlin, hasil perlu ditingkatkan dengan analisis simbol dari Kotlin compiler/IDE.
