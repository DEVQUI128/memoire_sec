# � Notes - Application DevSecOps

Une application web complète de prise de notes construite avec **Flask**, démontrant les meilleures pratiques de sécurité modernes et l'approche **DevSecOps**.

## 📋 Caractéristiques

### Fonctionnalités Principales
- ✅ Authentification sécurisée (inscription/connexion)
- ✅ Création, lecture, modification et suppression de notes (CRUD)
- ✅ Gestion multi-utilisateurs (isolation des notes par utilisateur)
- ✅ Interface utilisateur moderne et responsive

### Sécurité Intégrée
- 🔒 Hachage des mots de passe (PBKDF2 avec Werkzeug)
- 🛡️ Protection CSRF sur tous les formulaires (Flask-WTF)
- 🔍 Protection XSS (autoescape Jinja activé)
- 🗄️ Protection SQL Injection (SQLAlchemy ORM)
- 👤 Contrôle d'accès (authentification + vérification propriété)
- 🍪 Sessions sécurisées (HTTP-only cookies)
- 📊 Headers de sécurité (CSP, X-Frame-Options, etc. via Talisman)
- 🔐 Analyse SAST automatique (SonarQube)

## 🛠️ Stack Technologique

### Backend
- **Python 3.x**
- **Flask** - Framework web léger
- **SQLAlchemy** - ORM pour base de données
- **Flask-Login** - Gestion des sessions
- **Flask-WTF** - Protection CSRF + formulaires
- **Werkzeug** - Hachage sécurisé des mots de passe
- **Flask-Talisman** - Headers de sécurité HTTP

### Frontend
- **HTML5**
- **CSS3** (responsive design)
- **JavaScript vanilla**

### Base de Données
- **SQLite** (développement)

### Sécurité
- **SonarQube** - Analyse SAST complète (qualité + sécurité)

## 📦 Installation

### 1. Cloner le projet

```bash
cd notes-secure
```

### 2. Créer un environnement virtuel

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Initialiser la base de données

```bash
# Lance l'application qui crée la BD automatiquement
python run.py
```

## 🚀 Lancer l'Application

```bash
# Mode développement
python run.py
```

L'application sera accessible à: **http://localhost:5000**

## 📁 Structure du Projet

```
notes-secure/
├── app/
│   ├── __init__.py          # Initialisation Flask + extensions
│   ├── models.py            # Modèles SQLAlchemy (User, Note)
│   ├── routes.py            # Routes Flask + endpoints
│   ├── forms.py             # Formulaires WTForms avec validation
│   ├── security.py          # Utilitaires de sécurité
│   ├── templates/           # Templates HTML Jinja2
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── dashboard.html
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── notes/
│   │   │   ├── create.html
│   │   │   ├── edit.html
│   │   │   └── view.html
│   │   └── errors/
│   │       ├── 404.html
│   │       ├── 403.html
│   │       └── 500.html
│   └── static/              # Assets frontend
│       ├── style.css        # Styles CSS
│       └── script.js        # JavaScript client
├── config.py                # Configuration Flask
├── run.py                   # Point d'entrée
├── requirements.txt         # Dépendances Python
├── .semgrep.yml             # Configuration Semgrep
└── README.md                # Ce fichier

```

## 🔐 Endpoints Disponibles

### Authentification
- `GET  /`              - Page d'accueil
- `GET  /register`      - Formulaire inscription
- `POST /register`      - Traitement inscription
- `GET  /login`         - Formulaire connexion
- `POST /login`         - Traitement connexion
- `GET  /logout`        - Déconnexion (protégé)

### Notes
- `GET  /dashboard`     - Tableau de bord utilisateur (protégé)
- `GET  /notes/create`  - Formulaire création (protégé)
- `POST /notes/create`  - Création note (protégé)
- `GET  /notes/<id>`    - Voir détails note (protégé + propriétaire)
- `GET  /notes/<id>/edit` - Formulaire modification (protégé + propriétaire)
- `POST /notes/<id>/edit` - Modification note (protégé + propriétaire)
- `POST /notes/<id>/delete` - Suppression note (protégé + propriétaire)

## 🔒 Exigences de Sécurité

### Validation des Entrées
- **Username**: 3-50 caractères, alphanumériques + underscore
- **Email**: Format email valide
- **Password**: Min 8 caractères, 1 majuscule, 1 minuscule, 1 chiffre
- **Note Title**: Max 200 caractères
- **Note Content**: Max 5000 caractères

### Protection CSRF
Tous les formulaires POST incluent un token CSRF généré automatiquement.

### Contrôle d'Accès
Chaque utilisateur ne peut voir/modifier/supprimer que ses propres notes via vérification `owner_id`.

## 🔍 SonarQube - Analyse de Sécurité

Analyse SAST complète pour détecter les vulnérabilités de sécurité et les problèmes de qualité de code.

### Installation Rapide

Voir le guide complet : [INSTALLATION_SONARQUBE.md](INSTALLATION_SONARQUBE.md)

```bash
# 1. Télécharger SonarQube depuis https://www.sonarqube.org/downloads/
# 2. Démarrer le serveur SonarQube
# 3. Installer SonarQube Scanner
# 4. Lancer l'analyse
```

### Lancer une Analyse

**Windows (Batch)** :

```bash
run_sonarqube.bat
```

**Windows (PowerShell)** :

```powershell
.\run_sonarqube.ps1 -Token "votre-token"
```

**Commande manuelle** :

```bash
sonar-scanner \
  -Dsonar.projectBaseDir=. \
  -Dsonar.host.url=http://localhost:9000 \
  -Dsonar.login=votre-token
```

### Consulter les Résultats

Après l'analyse : **http://localhost:9000/dashboard**

### Détecte

✅ Injections SQL  
✅ Injections XSS  
✅ Authentification faible  
✅ Gestion des secrets  
✅ Code smell  
✅ Bugs potentiels  
✅ Dépendances vulnérables

## 🧪 Testing

### Test manuel recommandé

1. **Page d'accueil**: `http://localhost:5000/`
2. **Inscription**: Créer un nouveau compte
3. **Connexion**: Se connecter avec le compte créé
4. **Créer une note**: Ajouter une première note
5. **Lire**: Voir les détails de la note
6. **Modifier**: Éditer la note
7. **Supprimer**: Supprimer la note
8. **Accès refusé**: Essayer d'accéder à une note d'un autre utilisateur

### Test de sécurité

Voir le guide détaillé : [INSTALLATION_SONARQUBE.md](INSTALLATION_SONARQUBE.md)

```bash
# Lancer SonarQube Scanner
run_sonarqube.bat  # Windows
./run_sonarqube.ps1  # Windows PowerShell
sonar-scanner  # Commande manuelle

# Vérifier les alertes
# http://localhost:9000/dashboard
```

## 📚 Documentation Sécurité

### Meilleures Pratiques Implémentées

1. **Hash des Mots de Passe**
   ```python
   user.set_password(password)  # PBKDF2 avec salt
   user.check_password(password)  # Vérification sécurisée
   ```

2. **Protection CSRF**
   ```html
   {{ form.hidden_tag() }}  <!-- Token auto-inséré -->
   ```

3. **Protection XSS**
   ```html
   {{ variable }}  <!-- Auto-échappé par Jinja2 -->
   ```

4. **SQLAlchemy (pas de SQL Injection)**
   ```python
   user = User.query.filter_by(username=username).first()
   # Requête paramétrée automatique
   ```

5. **Contrôle d'Accès**
   ```python
   check_note_ownership(note, current_user)  # Vérification propriété
   ```

## 🚨 Variables d'Environnement

Pour la production, définir:

```bash
FLASK_ENV=production
SECRET_KEY=votre-clé-secrète-très-longue
```

## 📝 Exemples de Sécurité

### ❌ Mauvais
```python
# SQL Injection
user = User.query.raw(f"SELECT * FROM users WHERE username='{username}'")
```

### ✅ Bon
```python
# SQLAlchemy ORM
user = User.query.filter_by(username=username).first()
```

---

### ❌ Mauvais
```python
# XSS
return f"<h1>{user_input}</h1>"
```

### ✅ Bon
```html
<!-- Jinja2 échappe automatiquement -->
<h1>{{ user_input }}</h1>
```

---

### ❌ Mauvais
```python
# Mot de passe en clair
user.password = password
```

### ✅ Bon
```python
# Hash sécurisé
user.set_password(password)
```

## 🎯 Objectif DevSecOps

Ce projet démontre l'intégration de la sécurité dès le départ du cycle de développement:

1. ✅ **Conception sécurisée** (validation, hachage, etc.)
2. ✅ **Code sécurisé** (ORM, autoescape, CSRF tokens)
3. ✅ **Analyse continue** (Semgrep SAST)
4. ✅ **Tests de sécurité** (validation manuelle)
5. ✅ **Documentation** (ce README)

## 📊 Rapport SonarQube pour Mémoire

Pour générer des rapports exploitables :

```bash
# Lancer l'analyse
sonar-scanner -Dsonar.host.url=http://localhost:9000 -Dsonar.login=token

# Les résultats sont disponibles dans le dashboard SonarQube
# http://localhost:9000/dashboard
```

### Exporter les Données

Depuis SonarQube, on peut :

1. **Dashboard** : Prendre des screenshots des métriques
2. **API REST** : Exporter les données en JSON/XML
3. **Export CSV** : Exporter les problèmes détaillés
4. **Webhooks** : Intégrer avec des outils externes

### Utiliser pour Mémoire

Comparer DevOps vs DevSecOps :

| Approche | Description | Vulnérabilités | Temps Correction |
|----------|-------------|-----------------|------------------|
| **DevOps** | Sécurité après développement | Plus nombreuses | Plus long |
| **DevSecOps** | Sécurité intégrée | Détectées tôt | Correction rapide |

Utiliser les rapports SonarQube pour prouver l'efficacité de DevSecOps.

## 🤝 Contribution

Ce projet est à usage académique. Pour améliorations:

1. Lancer Semgrep: `semgrep --config=auto .`
2. Corriger les vulnérabilités
3. Tester les fonctionnalités
4. Documenter les changements

## 📄 License

Projet académique - Libre d'utilisation

## 👨‍💻 Auteur

Développé comme démonstration DevSecOps

---

**Bon développement sécurisé!** 🔐
