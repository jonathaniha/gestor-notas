# Desktop Notes & Tag Manager (PyQt5)

A modular, clean-architecture desktop application built with Python and **PyQt5** for creating, managing, and categorizing personal notes with custom tags, keyboard zoom controls, and persistent JSON storage.

---

## Key Features

- **Full Note CRUD Operations:** Create, inspect, update, and delete notes seamlessly through a decoupled business logic manager.
- **Dynamic Tagging System:** Assign, remove, and filter notes dynamically using custom tag metadata.
- **Defensive JSON Persistence:** Eliminates fragmented text files by centralizing storage in a single `notas.json` file, guarded against missing files and malformed payloads (`JSONDecodeError`).
- **Keyboard Zoom Navigation:** Interactive text scaling (Zoom In, Zoom Out, Reset) via keyboard shortcuts.
- **Separation of Concerns (SoC):** Cleanly decouples the UI layer (PyQt5) from the domain logic (`NotesManager`) and disk I/O operations (`storage.py`).

---

## Architecture & Directory Layout

```text
├── AppNotas-Textos.py    # UI Layer: PyQt5 event handling, signals, and widgets
├── notes_manager.py      # Domain Layer: In-memory CRUD operations and validation
├── storage.py            # Persistence Layer: Defensive JSON read/write operations
├── requirements.txt      # Pinned external dependencies (PyQt5)
├── .gitignore            # Excludes venv/, temporary JSON tests, and caches
└── README.md             # Technical documentation
```

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <YOUR_REPOSITORY_URL>
   cd gestor_notas
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

Launch the desktop application:

```bash
python AppNotas-Textos.py
```

---

## Author

Developed by *Jonathan Iha* — focused on clean Python architectures, defensive programming, and QA Automation standards.