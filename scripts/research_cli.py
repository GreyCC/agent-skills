"""Start a separate Codex CLI from a desktop-launched shell, with normal sandbox policy."""
import os
import shutil
import subprocess
import sys


def cli_environment(parent):
    env = parent.copy()
    if os.name == "nt" and env.get("CODEX_WINDOWS_REGISTERED_CORE") == "1":
        # A standalone CLI has no desktop core registration of its own.
        env.pop("CODEX_WINDOWS_REGISTERED_CORE")
    return env


def invoke(args, **kwargs):
    program = shutil.which("codex.exe" if os.name == "nt" else "codex")
    if not program:
        raise FileNotFoundError("Codex CLI was not found on PATH")
    return subprocess.run([program, *args], env=cli_environment(os.environ), **kwargs)


if __name__ == "__main__":
    sys.exit(invoke(sys.argv[1:]).returncode)
