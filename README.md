# VRNG

A lightweight random number generator for Windows.

VRNG displays a small always-on-top window that allows you
to generate random results against configurable probabilities.

## Features

- Random number generation between 1 and 100.
- Configurable probability buttons.
- Customizable result colors.
- Always-on-top window.
- External JSON configuration.
- No Python installation required to run the Windows executable.

## Requirements

- Windows 10 or later (64-bit).

## Usage

Download `VRNG.exe` and `config.json` from the latest release.

Place both files in the same directory and launch `VRNG.exe`.

## Configuration

Example `config.json`:

```json
{
    "buttons": [5, 15, 25, 50, 75, 85, 95],
    "colors": {
        "no": "#ff2222",
        "yes": "#22ff22"
    },
    "location": {
        "left": 0,
        "top": 0
    }
}
```

## Development

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/vrng.git
cd vrng
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install development dependencies:

```bash
pip install -e ".[dev]"
```

Run the application:

```bash
python -m vrng
```

Run tests:

```bash
pytest
```

Run lint:

```bash
ruff check .
```

## Build

On Windows:

```powershell
pyinstaller --noconfirm --clean --onefile --windowed `
    --name VRNG `
    --add-data "assets/config.json;assets" `
    src/vrng/__main__.py

Copy-Item assets/config.json dist/config.json
```

## License

MIT
