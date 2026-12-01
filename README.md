# NRB VPS Discord Bot

A Discord slash-command bot for deploying and managing per-user Linux root filesystems using PRoot.

## Included commands

- `/deploy` — deploy Ubuntu, Debian, or Alpine root filesystem.
- `/vps` — show your VPS details.
- `/terminal` — start or retrieve your SSHX terminal link.
- `/manage` — start, stop, restart, reinstall, refresh terminal URL, view info, or delete.
- `/delete confirm:DELETE` — permanently delete your own VPS.
- `/admin-vps-list` — list all VPS instances (admins only).
- `/admin-manage` — manage any VPS (admins only).

## Install

Requirements: Linux x86_64, Python 3.11.4+, network access, and enough storage.

```bash
cd Bot
cp .env.example .env
nano .env
cat > requirements.txt <<'EOF'
discord.py>=2.3.0
psutil>=5.9.0
python-dotenv>=1.0.0
EOF
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
chmod +x start.sh
./start.sh
```

Set `BOT_TOKEN` to a **new** Discord bot token and `ADMIN_IDS` to your Discord user ID. Never upload `.env` to GitHub.

## Important limitations and security

- This project uses PRoot, not KVM or a true virtual machine.
- The configured RAM/CPU/disk values are allocation labels; this project does not enforce hard limits.
- PRoot is not a security boundary. Do not run this as a multi-tenant public hosting service for untrusted users. A real hosting service needs strong isolation, quotas, resource controls, monitoring, and a dedicated VM/container backend.
- SSHX links grant terminal access to whoever possesses them. Share them privately and rotate/revoke sessions when needed.
- The bot needs the appropriate Discord application/bot permissions and slash-command registration.
- Runtime data is stored in `vps/` and `vps-data.json`; back these up before updates.

## GitHub

Upload the project source, but do **not** upload `.env`, VPS data, downloaded root filesystems, or bot tokens.
