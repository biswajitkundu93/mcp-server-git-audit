# mcp-server-git-audit

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A **Model Context Protocol (MCP)** server for repository diff analysis, commit history auditing, and automated release-note generation.

## ✨ Features
- **Commit History Audit:** Inspect recent commits, authors, and conventional-commit compliance.
- **Diff Summarization:** Retrieve bounded `git diff` statistics between branches or tags.
- **Release Notes:** Group commits by `feat`, `fix`, and `chore` prefixes for instant changelogs.

## 🚀 Quick Start

```bash
pip install mcp
python server.py
```

## 🛠️ Available Tools
| Tool | Description |
| :--- | :--- |
| `get_recent_commits` | Lists recent commits with hash, author, date, and subject. |
| `get_diff_stats` | Returns `--stat` diff summary between two Git refs. |
| `generate_release_notes` | Groups commits since a given tag into a structured changelog. |

## 📄 License
MIT © [Biswajit Kundu](https://biswajitkundu.com)
