<div align="center">

<h1>📔 Personal Journal Manager</h1>
<p><em>Your private Python-powered diary · Write · Search · Reflect 🌙</em></p>

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/HarshalVora86/File_Operator?style=for-the-badge&logo=github&color=yellow)](https://github.com/HarshalVora86/File_Operator)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=for-the-badge&logo=github)](https://github.com/HarshalVora86/File_Operator/issues)

<br/>

> **A clean, menu-driven Python journal app** that lets you write, view, search and delete personal entries — all stored locally with automatic timestamps. 🎯

<br/>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="700"/>

</div>

---

## 📖 Table of Contents

- [⚡ What It Does](#-what-it-does)
- [🗂️ Project Structure](#️-project-structure)
- [🔄 Program Flow](#-program-flow)
- [🚀 Getting Started](#-getting-started)
- [🛠️ Features Overview](#️-features-overview)
- [📸 Screenshots](#-screenshots)
- [📌 Key Concepts Used](#-key-concepts-used)
- [🤝 Contributing](#-contributing)

---

## ⚡ What It Does

<div align="center">

![add](https://img.shields.io/badge/📝_Add_Entry-Write_journal_entries_with_auto_timestamp-E6F1FB?style=for-the-badge&labelColor=185FA5&color=E6F1FB)

![view](https://img.shields.io/badge/📖_View_Entries-Read_all_saved_journal_entries-EEEDFE?style=for-the-badge&labelColor=534AB7&color=EEEDFE)

![search](https://img.shields.io/badge/🔍_Search-Find_entries_by_keyword_or_date-EAF3DE?style=for-the-badge&labelColor=3B6D11&color=EAF3DE)

![delete](https://img.shields.io/badge/🗑️_Delete_All-Clear_all_entries_with_confirmation-FAECE7?style=for-the-badge&labelColor=993C1D&color=FAECE7)

![exit](https://img.shields.io/badge/👋_Exit-Clean_graceful_program_exit-FAEEDA?style=for-the-badge&labelColor=854F0B&color=FAEEDA)

</div>

---

## 🗂️ Project Structure

```
File_Operator/
│
├── 📄 PR_6.py          # Main entry point — interactive journal menu
├── 📓 journal.txt      # Auto-created file where entries are stored
└── 📘 README.md        # You're reading it!
```

---

## 🔄 Program Flow

```mermaid
flowchart TD
    A([🚀 Start PR_6.py]) --> B

    B{{"📔 Main Menu — Choose 1 to 5"}}

    B -->|1| C[📝 Add Entry]
    B -->|2| D[📖 View Entries]
    B -->|3| E[🔍 Search Entry]
    B -->|4| F[🗑️ Delete All]
    B -->|5| Z([👋 Exit])

    C --> C1[Take user input]
    C1 --> C2[Generate timestamp]
    C2 --> C3[Append to journal.txt]
    C3 --> CB[↩️ Back]

    D --> D1{File exists?}
    D1 -->|Yes| D2[Print all entries]
    D1 -->|No| D3[Show not found]
    D2 --> DB[↩️ Back]
    D3 --> DB

    E --> E1[Take keyword input]
    E1 --> E2[Split entries]
    E2 --> E3{Match found?}
    E3 -->|Yes| E4[Print matches]
    E3 -->|No| E5[Show no match]
    E4 --> EB[↩️ Back]
    E5 --> EB

    F --> F1{Confirm yes or no?}
    F1 -->|yes| F2[Clear journal.txt]
    F1 -->|no| F3[Cancel]
    F2 --> FB[↩️ Back]
    F3 --> FB

    CB --> B
    DB --> B
    EB --> B
    FB --> B

    style A fill:#6c63ff,color:#fff,stroke:none
    style Z fill:#6c63ff,color:#fff,stroke:none
    style B fill:#1D9E75,color:#fff,stroke:none
    style C3 fill:#185FA5,color:#fff,stroke:none
    style F2 fill:#993C1D,color:#fff,stroke:none
    style CB fill:#888780,color:#fff,stroke:none
    style DB fill:#888780,color:#fff,stroke:none
    style EB fill:#888780,color:#fff,stroke:none
    style FB fill:#888780,color:#fff,stroke:none
```

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+** (uses `match`/`case` syntax)
- No external libraries needed — pure standard library! 🎉

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/HarshalVora86/File_Operator.git

# 2. Navigate to the project folder
cd File_Operator

# 3. Run the journal
python PR_6.py
```

> ✅ That's it! No `pip install` needed. A `journal.txt` file is auto-created on first entry.

---

## 🛠️ Features Overview

### 📝 Add Entry — `case 1`

Captures your journal entry, attaches an automatic timestamp using `datetime.now()`, and appends it to `journal.txt` so previous entries are never lost.

```python
timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
with open("journal.txt", "a") as file:
    file.write(f"{timestamp}\n{entry}\n\n")
```

---

### 📖 View All Entries — `case 2`

Reads the entire `journal.txt` and prints all entries. Handles `FileNotFoundError` gracefully if no entries exist yet.

---

### 🔍 Search Entry — `case 3`

Splits the journal into individual entries, filters by keyword or date using case-insensitive matching, and prints only the relevant results.

```python
matched = [e for e in entries if search_item.lower() in e.lower()]
```

---

### 🗑️ Delete All Entries — `case 4`

Asks for confirmation before wiping the journal. Uses a safety prompt (`yes/no`) to prevent accidental deletion.

---

### 📌 File Storage — `journal.txt`

| Format | Example |
|--------|---------|
| Timestamp | `[2026-03-14 18:12:33]` |
| Entry | `I am learning Python.` |
| Separator | *(blank line between entries)* |

---

## 📸 Screenshots

<div align="center">

**🏠 Main Menu**

![Main Menu](S1.png)

**📖 View — No Entries Yet**

![No Entries](S2.png)

**📝 Add Entry**

![Add Entry](S3.png)

**📖 View All Entries**

![View Entries](S4.png)

**🔍 Search Entry**

![Search](S5.png)

**🗑️ Delete All Entries**

![Delete](S6.png)

**👋 Exit**

![Exit](S7.png)

</div>

---

## 📌 Key Concepts Used

```python
✅ File Handling          — open() with 'a', 'r', 'w' modes
✅ match / case           — Python 3.10+ structural pattern matching
✅ datetime module        — Auto timestamp with strftime()
✅ Exception Handling     — FileNotFoundError gracefully caught
✅ String Manipulation    — split(), lower(), list comprehension
✅ User Input Validation  — Confirmation prompt before destructive action
✅ Persistent Storage     — Data saved to journal.txt across sessions
```

---

## 🤝 Contributing

Contributions, ideas, and bug reports are welcome! 🙌

```bash
git checkout -b feature/your-feature-name
git commit -m "✨ Add: your feature description"
git push origin feature/your-feature-name
```

---

<div align="center">

⭐ **If you found this useful, drop a star on the repo!** ⭐

<img src="https://user-images.githubusercontent.com/74038190/212284158-e840e285-664b-44d7-b79b-e264b5e54825.gif" width="400"/>

*Built with ❤️ and Python*

<img src="https://komarev.com/ghpvc/?username=HarshalVora86&label=Profile+Views&color=0e75b6&style=flat" alt="profile views" />

</div>
