"""Application de démonstration, version CORRIGÉE (voir FIXES.md)."""
import hashlib
import os
import secrets
import sqlite3
import subprocess
import ipaddress

import yaml
from flask import Flask, abort, request

app = Flask(__name__)

# Le jeton vient de l'environnement (secret CI / gestionnaire de secrets), jamais du code.
API_TOKEN = os.environ.get("API_TOKEN", "")


def get_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute("INSERT INTO users (name) VALUES ('alice'), ('bob')")
    return conn


@app.route("/user")
def user():
    name = request.args.get("name", "")
    cur = get_db().cursor()
    # Requête paramétrée : la valeur n'est jamais interprétée comme du SQL.
    cur.execute("SELECT id, name FROM users WHERE name = ?", (name,))
    return {"users": cur.fetchall()}


@app.route("/ping")
def ping():
    try:
        host = str(ipaddress.ip_address(request.args.get("host", "127.0.0.1")))
    except ValueError:
        abort(400)
    # Liste d'arguments, sans shell : aucune interprétation de métacaractères.
    out = subprocess.run(["ping", "-c", "1", host], capture_output=True, timeout=5, check=False)
    return out.stdout


@app.route("/config", methods=["POST"])
def config():
    data = yaml.safe_load(request.data)
    return {"keys": list(data or {})}


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt.hex() + ":" + digest.hex()


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
