# [CAS IMAGE / IaC] Dockerfile volontairement mal configuré :
#  - image de base Python 3.8 en fin de vie, tag non épinglé par digest
#  - ADD au lieu de COPY, tout le contexte copié
#  - conteneur exécuté en root, pas de HEALTHCHECK
FROM python:3.8-slim
ADD . /app
WORKDIR /app
RUN pip install -r requirements.txt
EXPOSE 5000
CMD ["python", "app/app.py"]
