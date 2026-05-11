# TkinterCalculator

A feature-rich, vibrant desktop calculator built with Python and Tkinter.

Features

- **Colorful UI** — Color-coded buttons (operators, equals, clear, backspace) with hover effects
- **Calculation History** — Scrollable history panel showing all past calculations
- **Keyboard Support** — Full keyboard input for digits, operators, Enter, Backspace, and Escape
- **Decimal Input** — Decimal point button with duplicate-decimal prevention
- **Backspace** — Delete the last entered character
- **Chained Operations** — Automatically evaluates pending operations when chaining (e.g. `3 + 4 * 2`)
- **Smart Formatting** — Whole-number results display as integers (`3` instead of `3.0`)
- **Error Handling** — Division by zero and invalid inputs show `Error` without crashing

 Getting Started

 Prerequisites

- Python 3.x
- Tkinter (bundled with standard Python installations)

 Run the App

```bash
python calculator.py
```

 Keyboard Shortcuts

| Key              | Action              |
|------------------|---------------------|
| `0–9`            | Enter digit         |
| `+ - * /`        | Operator            |
| `.`              | Decimal point       |
| `%`              | Percentage          |
| `Enter`          | Evaluate (`=`)      |
| `Backspace`      | Delete last digit   |
| `Escape`         | Clear all (`C`)     |

 Color Theme

| Element         | Color         |
|-----------------|---------------|
| Background      | `#0d0d0d`     |
| Number keys     | `#1e1e2e` (dark blue)  |
| Operators       | `#ff6b35` (vivid orange) |
| Equals (`=`)    | `#06d6a0` (neon teal)    |
| Clear (`C`)     | `#ef233c` (red)          |
| Backspace (`⌫`) | `#f77f00` (amber)        |
| Special (`% .`) | `#7b2d8b` (purple)       |

 Project Structure

```
calculator.py   # Main application file
README.md       # Project documentation
```

 Built With

- [Python](https://www.python.org/) — Core language
- [Tkinter](https://docs.python.org/3/library/tkinter.html) — GUI framework (standard library)

 License

This project is open source and free to use.
