"""Application de démonstration VOLONTAIREMENT VULNÉRABLE.

Chaque faille est un cas de test maîtrisé pour la plateforme DevSecOps.
Elle ne doit jamais être déployée ni exposée sur un réseau.
Voir FIXES.md pour la correction de chaque cas.
"""
import hashlib
import sqlite3
import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)

# [CAS SECRET] Jeton FACTICE, ne donne accès à rien.
# Détecté par la règle Gitleaks personnalisée `demo-fake-token`.
API_TOKEN = "DEMO_9F2KQ7XW4LMZ8RT1VBN6YC3HJD5PAE0S"


def get_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute("INSERT INTO users (name) VALUES ('alice'), ('bob')")
    return conn


@app.route("/user")
def user():
    name = request.args.get("name", "")
    cur = get_db().cursor()
    # [CAS SAST] Injection SQL : la requête est construite par f-string.
    cur.execute(f"SELECT id, name FROM users WHERE name = '{name}'")
    return {"users": cur.fetchall()}


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # [CAS SAST] Injection de commande : entrée utilisateur passée à un shell.
    out = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return out


@app.route("/config", methods=["POST"])
def config():
    # [CAS SAST] Désérialisation YAML non sûre.
    data = yaml.load(request.data, Loader=yaml.Loader)
    return {"keys": list(data or {})}


def hash_password(password: str) -> str:
    # [CAS SAST] Hachage faible pour un mot de passe.
    return hashlib.md5(password.encode()).hexdigest()


if __name__ == "__main__":
    # [CAS SAST] Mode debug activé et écoute sur toutes les interfaces.
    app.run(host="0.0.0.0", debug=True)
