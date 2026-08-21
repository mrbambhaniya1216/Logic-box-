# 🧠 Logic Box

> A simple, menu-driven Python console application for generating star patterns and analyzing number ranges — built as a hands-on exercise in control flow, loops, and structured pattern matching.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)
![License](https://img.shields.io/badge/License-MIT-blue)

---

## 📋 Overview

**Logic Box** is a lightweight, interactive command-line tool that runs in a continuous loop, offering the user a small menu of utilities:

- 🔺 Generate a star pattern
- 🔢 Analyze a range of numbers (even/odd breakdown + sum)
- 🚪 Exit gracefully

It's a compact demonstration of core Python fundamentals — `while` loops, `match-case` statements, `for` loops, conditional logic, and clean user I/O — packaged into one self-contained script.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🖥️ **Interactive Menu** | Simple numbered menu that loops until the user chooses to exit |
| 🔺 **Pattern Generator** | Prints a star (`*`) pyramid pattern to the console |
| 🔢 **Range Analyzer** | Classifies every number in a given range as even or odd, then computes the total sum |
| ⚠️ **Input Guarding** | Falls back to an "invalid choice" message for unrecognized menu options |
| 🔁 **Continuous Loop** | Keeps running until the user explicitly exits (option `3`) |

---

## 🗺️ Flow Chart

```mermaid
flowchart TD
    A([🚀 Start Program]) --> B[/📺 Display Menu/]
    B --> C{👤 Get User Choice}
    C -->|1️⃣ Generate Pattern| D[📥 Input: number of rows]
    D --> E[🔺 Print star pattern]
    E --> B

    C -->|2️⃣ Analyze Range| F[📥 Input: start & end of range]
    F --> G[🔁 Loop through each number]
    G --> H{Number even or odd?}
    H -->|Even| I[🟢 Print 'even']
    H -->|Odd| J[🔴 Print 'odd']
    I --> K[➕ Add to running total]
    J --> K
    K --> G
    G -->|Loop finished| L[📊 Print sum of range]
    L --> B

    C -->|3️⃣ Exit| M[👋 Print Goodbye message]
    M --> N([🏁 End Program])

    C -->|❌ Invalid Choice| O[⚠️ Print error message]
    O --> B
```

---

## 🖼️ Sample Run

A real terminal session showing all three menu options in action — pattern generation, range analysis, and exit.

![Logic Box sample output](./assets/sample_output.png)

```
========== LOGIC BOX ==========
select an option
1. Generate a pattern
2. Analyze a range of numbers
3. Exit
Enter your choice: 1
Enter the number of rows for the pattern : 5
Pattern:
*
**
***
****
*****
```

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Core Concepts Used:** `while` loops, `match-case`, `for` loops, string formatting (f-strings), user input handling

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher (required for `match-case` syntax)

### Run it locally

```bash
# 1. Clone or download the project
git clone <your-repo-url>
cd logic-box

# 2. Run the script
python "logic box.py"
```

You'll be greeted with the menu — just follow the prompts! 🎉

---

## 📂 Project Structure

```
logic-box/
├── logic box.py        # Main application script
├── README.md            # Project documentation (you are here)
└── assets/
    └── sample_output.png
```

---

## 🔭 Future Improvements

A few enhancements planned to round the project out further:

- [ ] Make the pattern generator actually use the user-entered `rows` value (currently prints a fixed 5-row pattern)
- [ ] Add input validation to gracefully handle non-numeric entries instead of crashing
- [ ] Support inverted / diamond pattern shapes
- [ ] Add unit tests for the range-analysis logic
- [ ] Package as a proper CLI tool with `argparse`

---

## 👤 Author

Built as a self-directed learning exercise to practice Python fundamentals and clean console-based UX.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
