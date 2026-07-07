# Claude Code Limit Status Line

> A lightweight, dependency-free status line for Claude Code that displays your remaining usage with color-coded progress bars and reset countdowns.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Claude Code](https://img.shields.io/badge/Claude_Code-v1.2.80%2B-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

**Claude Code Limit Status Line** enhances the Claude Code terminal experience by displaying your remaining usage directly in the status line.

Instead of guessing how much quota you have left, you'll always have a quick visual overview of:

* ⏱ Remaining **5-hour** usage
* 📅 Remaining **7-day** usage
* 📊 Color-coded progress bars
* ⏳ Time remaining until each limit resets
* 🧠 Context window usage

The script is completely self-contained and uses only Python's standard library.

---

## Features

* ✅ Zero external dependencies
* ✅ Lightweight and fast
* ✅ Color-coded usage indicators
* ✅ Reset countdown timers
* ✅ Context window usage display
* ✅ Gracefully handles unavailable usage data
* ✅ Easy integration with Claude Code

---

## Example Output

```text
🤖 Claude Sonnet 4 | ctx 34%

⏱ 5h ███████░░░ 72% left (resets in 1h42m, at 16:30)

📅 7d █████████░ 91% left (resets in 3d12h, at 09:00)
```

When usage information is not yet available:

```text
🤖 Claude Sonnet 4 | usage data pending first response…
```

---

## Requirements

* Claude Code **v1.2.80 or newer**
* Python **3.9+**

> **Note**
>
> Usage information (`rate_limits`) is only available after Claude Code has received its first response in the current session.

---

## Installation

### 1. Download the script

Clone this repository or download:

```text
claude-limit-statusline.py
```

Place it somewhere convenient, for example:

```text
~/.claude/
```

---

### 2. Configure Claude Code

Edit your Claude Code `settings.json`:

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 /absolute/path/to/claude-limit-statusline.py"
  }
}
```

Replace the path with the actual location of the script.

Windows example:

```json
{
  "statusLine": {
    "type": "command",
    "command": "python C:/Users/YourName/.claude/claude-limit-statusline.py"
  }
}
```

---

## How It Works

Claude Code periodically sends status information to the configured command as JSON via **stdin**.

This script:

1. Reads the incoming JSON.
2. Extracts:

   * model name
   * context window usage
   * 5-hour usage
   * 7-day usage
3. Formats the data into an easy-to-read status display.
4. Prints the result back to Claude Code.

No network requests are made, and no user data is transmitted anywhere.

---

## Color Indicators

| Color     | Remaining Usage |
| --------- | --------------: |
| 🟢 Green  |         50–100% |
| 🟡 Yellow |          20–49% |
| 🔴 Red    |           0–19% |

---

## Graceful Fallback

If Claude Code has not yet populated usage information, the script automatically falls back to:

```text
usage data pending first response…
```

rather than displaying errors or incomplete information.

---

## Why This Project?

Claude Code already exposes useful usage information internally, but it's not presented in a concise, human-friendly way.

This project turns that raw data into a clean, readable dashboard that stays visible while you work, making it easy to:

* Monitor remaining usage
* Plan longer coding sessions
* Avoid unexpectedly reaching your limits
* Keep context usage visible

---

## Contributing

Pull requests, feature suggestions, and bug reports are welcome.

If you have ideas for additional status indicators or improvements, feel free to open an issue or submit a PR.

---

## License

Released under the MIT License.
