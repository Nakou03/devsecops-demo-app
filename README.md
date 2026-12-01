# Application de démonstration volontairement vulnérable

> ⚠️ **Ne jamais déployer cette application.** Elle sert uniquement à tester la
> [plateforme DevSecOps](https://github.com/Nakou03/devsecops-platform). Elle ne
> contient aucun vrai secret et ne touche à aucun système tiers.

Chaque faille est un cas de test maîtrisé, repéré par un commentaire `[CAS …]` :

| Contrôle | Cas de test | Fichier | Effet attendu |
|---|---|---|---|
| SAST | injection de commande via `shell=True` | `app/app.py` | **bloque** |
| SAST | injection SQL, YAML non sûr, MD5, debug | `app/app.py` | avertit |
| SCA | PyYAML 5.3.1 (CVE-2020-14343, critique) | `requirements.txt` | **bloque** |
| Secrets | jeton factice `DEMO_…` | `app/app.py` | **bloque** |
| Image | Python 3.8 en fin de vie (OpenSSL, GnuTLS…) | `Dockerfile` | **bloque** |
| IaC | conteneur privilégié, SSH ouvert, S3 public, pas de `USER` | `Dockerfile`, `infra/` | **bloque** |

L'intégration à la plateforme tient dans [`.github/workflows/security.yml`](.github/workflows/security.yml).

## Scénario de démonstration

1. **Push du code vulnérable** : le workflow `security` démarre.
2. Les scanners produisent leurs rapports, et le job `décision` affiche le résumé.
3. La politique **bloque** le pipeline, les constats sont annotés sur le code.
4. **Correction** : appliquer les versions de `fixes/` (voir [FIXES.md](FIXES.md)).

   ```bash
   cp fixes/app/app.py app/app.py
   cp fixes/requirements.txt fixes/Dockerfile .
   cp -r fixes/infra/. infra/
   git commit -am "fix: corrige les failles détectées" && git push
   ```

5. **Nouveau pipeline vert** : 0 bloquant. Les avertissements restants sont des CVE
   de l'image de base sans correctif publié.

En local, sans GitHub : `../platform/scripts/scan.sh all . /tmp/rapports`.
