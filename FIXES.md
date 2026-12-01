# Corrections des cas de test

Les versions corrigées sont dans [`fixes/`](fixes/).

| Cas | Problème | Correction |
|---|---|---|
| Injection de commande | `subprocess.check_output(f"ping {host}", shell=True)` | liste d'arguments sans shell, et entrée validée comme adresse IP |
| Injection SQL | requête construite par f-string | requête paramétrée `execute("... = ?", (name,))` |
| YAML | `yaml.load(..., Loader=yaml.Loader)` exécute des objets arbitraires | `yaml.safe_load` |
| Mot de passe | `hashlib.md5` | `hashlib.scrypt` avec sel aléatoire |
| Debug | `debug=True`, écoute sur `0.0.0.0` | `debug=False`, `127.0.0.1` |
| Secret | jeton écrit dans le code | lu depuis l'environnement (`API_TOKEN`) |
| Dépendances | Flask 2.2.2, Werkzeug 2.2.2, Jinja2 3.1.2, PyYAML 5.3.1 | Flask 3.1.3, Werkzeug 3.1.9, Jinja2 3.1.6, PyYAML 6.0.4 |
| Image | `python:3.8` en fin de vie, `ADD .`, root | `python:3.13-slim` épinglée par digest, `COPY` ciblé, utilisateur non root, `HEALTHCHECK` |
| Terraform | bucket S3 en lecture publique, SSH ouvert à `0.0.0.0/0` | blocage de l'accès public, chiffrement KMS, versioning ; SSH limité au réseau d'administration |
| Kubernetes | conteneur privilégié, root, élévation de privilèges, tag `latest` | non root, `privileged: false`, capacités retirées, FS en lecture seule, ressources bornées, sondes, image par digest |

Les recommandations Checkov restantes (réplication, logs d'accès S3, NetworkPolicy…)
sont de sévérité LOW : de l'hygiène, ni bloquante ni signalée en avertissement.

## Cas particulier du secret

Retirer le jeton dans un nouveau commit fait passer le pipeline : l'analyse porte
sur les commits poussés. Mais **le secret reste dans l'historique Git**. Pour un vrai
secret, il faut dans l'ordre :

1. **le révoquer** immédiatement auprès du service concerné : c'est la seule
   mesure qui protège vraiment ;
2. le remplacer par un secret stocké dans le gestionnaire de secrets de la CI ;
3. réécrire l'historique (`git filter-repo`), ou déclarer l'ancienne fuite en
   exception justifiée si le secret est révoqué.

Une analyse complète (déclenchement manuel du workflow) signale toujours l'ancienne
fuite : c'est voulu.
