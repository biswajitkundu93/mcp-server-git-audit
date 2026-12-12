"""MCP Server for Git Repository Auditing and Release Note Generation."""

import subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("git-audit")


def _git(repo_path: str, args: list[str]) -> str:
    result = subprocess.run(
        ["git", "-C", repo_path, *args],
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "Git command failed")
    return result.stdout.strip()


@mcp.tool()
def get_recent_commits(repo_path: str = ".", limit: int = 20) -> list[dict]:
    """Return recent commits with hash, author, date, and subject."""
    safe_limit = max(1, min(limit, 100))
    raw = _git(repo_path, ["log", f"-n{safe_limit}", "--pretty=format:%H|%an|%ad|%s", "--date=short"])
    commits = []
    for line in raw.splitlines():
        parts = line.split("|", 3)
        if len(parts) == 4:
            commits.append({"hash": parts[0][:8], "author": parts[1], "date": parts[2], "subject": parts[3]})
    return commits


@mcp.tool()
def get_diff_stats(repo_path: str = ".", base_ref: str = "HEAD~1", head_ref: str = "HEAD") -> str:
    """Return git diff --stat between two refs."""
    return _git(repo_path, ["diff", "--stat", f"{base_ref}..{head_ref}"])


@mcp.tool()
def generate_release_notes(repo_path: str = ".", since_ref: str = "HEAD~10") -> dict:
    """Group commit subjects since a ref into features, fixes, and other changes."""
    raw = _git(repo_path, ["log", f"{since_ref}..HEAD", "--pretty=format:%s"])
    notes: dict[str, list[str]] = {"features": [], "fixes": [], "other": []}
    for line in raw.splitlines():
        lower = line.lower()
        if lower.startswith("feat"):
            notes["features"].append(line)
        elif lower.startswith("fix"):
            notes["fixes"].append(line)
        else:
            notes["other"].append(line)
    return notes


if __name__ == "__main__":
    mcp.run()
