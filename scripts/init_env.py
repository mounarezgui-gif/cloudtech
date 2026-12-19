#!/usr/bin/env python3
"""Crée .env à partir de .env.example en générant des secrets aléatoires robustes."""
import secrets
from pathlib import Path

root = Path(__file__).resolve().parent.parent
target = root / ".env"
if target.exists():
    raise SystemExit(".env existe déjà : rien n'a été modifié.")

replacements = {
    "POSTGRES_PASSWORD=": secrets.token_urlsafe(24),
    "JWT_SECRET=": secrets.token_urlsafe(48),
    "INTERNAL_API_KEY=": secrets.token_urlsafe(32),
}
lines = []
for line in (root / ".env.example").read_text(encoding="utf-8").splitlines():
    for prefix, value in replacements.items():
        if line.startswith(prefix):
            line = prefix + value
    lines.append(line)
target.write_text("\n".join(lines) + "\n", encoding="utf-8")
target.chmod(0o600)
print(".env créé avec des secrets aléatoires (permissions 600).")
