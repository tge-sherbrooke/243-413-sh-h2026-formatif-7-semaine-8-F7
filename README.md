# F07 -- Requetes REST API Adafruit IO

**Cours** : 243-413-SH -- Introduction aux objets connectes
**Semaine** : 8
**Type** : Formatif (non notee)
**Retries** : Illimites - poussez autant de fois que necessaire!

---

> **Pratique autonome** -- Ce formatif est une evaluation formative (non notee). Contrairement au laboratoire guide, vous devez completer les taches de maniere autonome. Les tests automatiques vous donnent une retroaction immediate a chaque push.

## Ce que vous avez appris en labo

Le laboratoire de la semaine 8 (checkpoints 1 et 2) vous a guide a travers :

- Connexion a l'API REST d'Adafruit IO avec la librairie `requests`
- Configuration des credentials via `os.environ.get()` (meme patron que semaine 5)
- Authentification par en-tete `X-AIO-Key` (methode securisee)
- Requetes GET (informations de feed, derniere valeur, historique) et POST (publier une valeur)
- Gestion des erreurs HTTP (404, 401) et patron `raise_for_status()`
- Conversion des valeurs string en float

Ce formatif vous demande d'appliquer ces competences de maniere autonome.

---

## Progressive Milestones

Ce formatif utilise des **jalons progressifs** avec retroaction detaillee :

| Jalon | Points | Verification |
|-------|--------|-------------|
| **Milestone 1** | 25 pts | Script existe, metadata PEP 723, import requests, credentials env vars, pas de cles codees en dur |
| **Milestone 2** | 35 pts | URL Adafruit IO v2, authentification X-AIO-Key, requete GET, requete POST, parsing JSON |
| **Milestone 3** | 40 pts | Plusieurs feeds, conversion float, statistiques de base, sortie formatee |

**Chaque test echoue vous dit** :
- Ce qui etait attendu
- Ce qui a ete trouve
- Une suggestion pour corriger

---

## Objectifs

Ce formatif vise a verifier que vous etes capable de :

1. Configurer un script Python avec les dependances embarquees (PEP 723)
2. Faire des requetes GET et POST vers l'API REST Adafruit IO
3. Authentifier avec le header `X-AIO-Key` (methode securisee)
4. Parser les reponses JSON
5. Calculer des statistiques de base (moyenne, min, max)

---

## Prerequis

- Avoir complete le labo semaine 8 (checkpoints 1 et 2)
- Compte Adafruit IO avec des donnees publiees (semaine 5 MQTT)
- Variables d'environnement configurees sur votre Raspberry Pi

---

## IMPORTANT : Securite des cles API

**NE COMMITTEZ JAMAIS VOS CLES API!**

Utilisez des variables d'environnement :

```bash
# Sur votre Raspberry Pi :
export ADAFRUIT_IO_USERNAME='votre_username'
export ADAFRUIT_IO_KEY='aio_xxxxx'

# Dans votre code :
import os
AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')
AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
```

---

## Fichier a completer

**`rest_client.py`** -- Le script contient des TODOs a remplir.

### Execution

```bash
uv run rest_client.py
```

> `uv run` installe automatiquement les dependances du bloc `# /// script`.

---

## Milestone 1 : Configuration du script (25 pts)

### Ce qui est verifie

1. `rest_client.py` existe dans le depot
2. Le bloc PEP 723 est present (`# /// script` avec `dependencies = ["requests"]`)
3. La librairie `requests` est importee
4. Les identifiants sont configures via `os.environ.get()` ou `os.getenv()`
5. Aucune cle API n'est codee en dur

### Ce que vous devez faire

```python
# /// script
# requires-python = ">=3.9"
# dependencies = ["requests"]
# ///

import os
import requests

AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')
AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
```

---

## Milestone 2 : Operations REST (35 pts)

### Ce qui est verifie

1. L'URL de base utilise le patron `io.adafruit.com/api/v2`
2. L'authentification utilise le header `X-AIO-Key`
3. Une requete GET est effectuee (`requests.get(`)
4. Une requete POST est effectuee (`requests.post(`)
5. Le parsing JSON est utilise (`.json()`)

### Ce que vous devez faire

```python
BASE_URL = f"https://io.adafruit.com/api/v2/{AIO_USERNAME}"
HEADERS = {"X-AIO-Key": AIO_KEY}

# GET : Recuperer les infos d'un feed
response = requests.get(f"{BASE_URL}/feeds/temperature", headers=HEADERS)
data = response.json()

# POST : Envoyer une valeur
response = requests.post(
    f"{BASE_URL}/feeds/temperature/data",
    headers=HEADERS,
    json={"value": 22.5}
)
```

---

## Milestone 3 : Traitement de donnees (40 pts)

### Ce qui est verifie

1. Interaction avec au moins 2 feeds differents (ex: temperature ET humidity)
2. Conversion des valeurs en `float()` (les valeurs Adafruit IO sont des strings!)
3. Utilisation du module `statistics` (mean, min, max)
4. Sortie formatee avec les resultats statistiques

### Ce que vous devez faire

> **Note** : Si vous n'avez qu'un seul feed avec des donnees (ex: `temperature`), vous pouvez creer un deuxieme feed de test directement via le dashboard Adafruit IO (bouton "+ New Feed") ou publier des valeurs de test via REST POST. L'important est que votre code interagisse avec au moins 2 feed keys differents.

```python
from statistics import mean

# Recuperer les donnees de plusieurs feeds
for feed_key in ["temperature", "humidity"]:
    response = requests.get(
        f"{BASE_URL}/feeds/{feed_key}/data",
        headers=HEADERS,
        params={"limit": 50}
    )
    data_points = response.json()

    # IMPORTANT : les valeurs sont des strings!
    values = [float(p["value"]) for p in data_points]

    print(f"=== {feed_key} ===")
    print(f"  Moyenne: {mean(values):.2f}")
    print(f"  Min: {min(values):.2f}")
    print(f"  Max: {max(values):.2f}")
```

---

## Workflow de soumission

```
+-------------------------------------------------------------+
|                    WORKFLOW FORMATIF F7                      |
+-------------------------------------------------------------+
|                                                              |
|  1. Configurer les variables d'environnement                 |
|     +-- export ADAFRUIT_IO_USERNAME='...'                    |
|     +-- export ADAFRUIT_IO_KEY='...'                         |
|                                                              |
|  2. Completer rest_client.py                                 |
|     +-- Importer requests                                    |
|     +-- Configurer credentials via env vars                  |
|     +-- Requetes GET et POST                                 |
|     +-- Parser JSON et calculer statistiques                 |
|                                                              |
|  3. Tester localement                                        |
|     +-- uv run rest_client.py                                |
|                                                              |
|  4. Pousser vers GitHub (SANS les cles!)                     |
|     +-- git add rest_client.py                               |
|     +-- git commit -m "feat: client REST Adafruit IO"        |
|     +-- git push origin main                                 |
|                                                              |
+-------------------------------------------------------------+
```

---

## Validation

Les tests automatiques valident votre code a chaque push.

1. Aller sur votre depot GitHub
2. Cliquer sur l'onglet **Actions**
3. Verifier les resultats des 3 milestones

En cas d'echec, lisez les messages d'erreur : ils indiquent exactement quoi corriger.

---

## Livrables

- [ ] `rest_client.py` complete avec toutes les operations REST
- [ ] Requetes GET et POST fonctionnelles
- [ ] Statistiques de base calculees sur les donnees
- [ ] **PAS DE CLES API DANS LE CODE!**

---

## Comment les tests valident votre code

Les tests automatiques de ce formatif utilisent l'**analyse statique** (AST et regex) pour verifier la structure de votre code **sans l'executer**. Cela signifie :

- Les tests ne se connectent PAS a Adafruit IO
- Les tests verifient que les bons imports, fonctions et patterns sont presents dans votre code
- Vos variables d'environnement n'ont pas besoin d'etre configurees sur GitHub

Concretement, les tests verifient :
- **Milestone 1** : Presence du bloc PEP 723, import `requests`, utilisation de `os.environ.get()`, absence de cles codees en dur
- **Milestone 2** : URL `io.adafruit.com/api/v2`, header `X-AIO-Key`, appels `requests.get()` et `requests.post()`, utilisation de `.json()`
- **Milestone 3** : Interaction avec 2+ feeds, conversion `float()`, utilisation du module `statistics`, sortie formatee

---

Bonne chance!
