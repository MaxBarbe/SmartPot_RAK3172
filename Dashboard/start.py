#!/usr/bin/env python3
"""Initialise les secrets locaux et démarre les services sans écraser les données."""
import pathlib, secrets, shutil, subprocess
p = pathlib.Path(__file__).resolve().parent
if not (p / ".env").exists():
    values = {"TTN_USERNAME": "pot-fleur@ttn", "TTN_API_KEY": "", "INFLUX_PASSWORD": secrets.token_urlsafe(24), "INFLUX_TOKEN": secrets.token_hex(32), "GRAFANA_PASSWORD": secrets.token_urlsafe(24), "NODE_RED_CREDENTIAL_SECRET": secrets.token_hex(32)}
    (p / ".env").write_text("".join(k + "=" + v + "\n" for k, v in values.items()))
    (p / ".env").chmod(0o600)
runtime = p / "runtime/node-red"
runtime.mkdir(parents=True, exist_ok=True)
for name in ["flows.json", "settings.js", "package.json", "package-lock.json"]:
    if not (runtime / name).exists(): shutil.copyfile(p / "node-red" / name, runtime / name)
subprocess.run(["docker", "compose", "run", "--rm", "--no-deps", "node-red", "npm", "ci", "--prefix", "/data", "--omit=dev"], cwd=p, check=True)
subprocess.run(["docker", "compose", "up", "-d"], cwd=p, check=True)
print("Dashboard : http://localhost:3000/d/smartpot-v5 — identifiant maxime ; mot de passe dans .env")
