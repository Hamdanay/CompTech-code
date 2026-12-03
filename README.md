# Syntax Analyzer: Pushdown Automata (PDA) for Postfix & Prefix Expressions

Repositori ini berisi implementasi program simulasi **Front-End Compiler** mini untuk memvalidasi ekspresi matematika berformat **Postfix (Reverse Polish Notation)** dan **Prefix (Polish Notation)** menggunakan model komputasi **Pushdown Automata (PDA)**.

---

## 📌 Fitur Utama & Arsitektur Sistem

1. **Lexical Analyzer (`lexer.py`)**  
   Mengadopsi model **Deterministic Finite Automata (DFA)** untuk melakukan tokenisasi teks mentah:
   * Mengabaikan spasi (*whitespace*).
   * Mengenali operand angka multi-digit dan variabel identifier (`d`).
   * Mengenali operator aritmatika biner `+`, `-`, `*`, `/` (`o`).
   * Menambahkan penanda akhir ekspresi / End-of-File (`$`).
   * Mengisolasi karakter tidak sah menjadi token error (`!`).

2. **PDA Postfix (`pda_postfix.py`)**  
   Bekerja dengan paradigma **Bottom-Up (Shift-Reduce)**:
   * Menggunakan stack untuk menampung ekspresi yang telah terbaca (`E`).
   * Operan di-*shift* ke stack, operator me-*reduce* dua operan teratas menjadi satu hasil ekspresi via transisi state perantara.
   * Diterima (*Accepted*) jika input habis tepat saat stack bersih kembali ke dasar ($Z_0$).

3. **PDA Prefix (`pda_prefix.py`)**  
   Bekerja dengan paradigma **Top-Down (Predictive Parsing)**:
   * Menggunakan stack untuk melacak kuota kebutuhan operan / "hutang operan" (`R`).
   * Operator biner menambah hutang operan di stack ($o, R \rightarrow RR$).
   * Setiap operan yang terbaca melunasi satu kebutuhan hutang ($d, R \rightarrow \varepsilon$).
   * Diterima (*Accepted*) jika seluruh hutang $R$ habis terbayar lunas bersamaan dengan tanda akhir input `$`.

4. **CLI Runner (`main.py`)**  
   Antarmuka interaktif terminal untuk menguji ekspresi matematika secara dinamis dengan opsi pelacakan transisi stack (*verbose trace*).

---

## 🧪 Kasus Uji & Spesifikasi Pengujian (Test Cases)

Berikut adalah matriks kasus uji untuk memvalidasi ketepatan implementasi automata terhadap grammar formal:

### 1. Kasus Uji Postfix (Bottom-Up Shift-Reduce)

| Input Ekspresi | Token Stream | Ekspektasi | Status Sintaks | Keterangan / Analisis Kasus |
| :--- | :--- | :---: | :---: | :--- |
| `harga pajak + 100 *` | `d d o d o $` | `True` | **VALID** | RPN valid: kombinasi variabel dan angka dengan operator biner seimbang |
| `2 3 +` | `d d o $` | `True` | **VALID** | Format postfix biner standar |
| `2 +` | `d o $` | `False` | **INVALID** | Kurang operand: operator `+` membutuhkan 2 operan sebelum operasi dijalankan |
| `2 3 4 +` | `d d d o $` | `False` | **INVALID** | Kelebihan operand: menyisakan operand yang tidak tereduksi di stack |
| `+ 2 3` | `o d d $` | `False` | **INVALID** | Salah notasi: format prefix ditolak oleh parser postfix (tidak diawali operand) |

### 2. Kasus Uji Prefix (Top-Down Predictive)

| Input Ekspresi | Token Stream | Ekspektasi | Status Sintaks | Keterangan / Analisis Kasus |
| :--- | :--- | :---: | :---: | :--- |
| `+ * 2 3 4` | `o o d d d $` | `True` | **VALID** | Format prefix bertingkat (*nested*) valid |
| `+ harga * pajak 100` | `o d o d d $` | `True` | **VALID** | Format prefix valid dengan kombinasi identifier variabel dan angka |
| `+ 2` | `o d $` | `False` | **INVALID** | Kurang operand: input habis (`$`) saat stack masih menyisakan hutang operand $R$ |
| `+ 2 3 4` | `o d d d $` | `False` | **INVALID** | Kelebihan operand: muncul operand saat seluruh kebutuhan $R$ sudah lunas di $Z_0$ |
| `2 3 +` | `d d o $` | `False` | **INVALID** | Salah notasi: format postfix ditolak oleh parser prefix |

---

## 🚀 Panduan Menjalankan Program

### Prasyarat
* Python versi 3.10 atau yang lebih baru.

### Langkah Eksekusi
1. Clone repositori ini:
   ```bash
   git clone https://github.com/Hamdanay/CompTech-code.git
   cd CompTech-code
