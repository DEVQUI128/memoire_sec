"""
Modèles de base de données pour l'application.
Utilise SQLAlchemy ORM pour éviter les injections SQL.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()


class User(UserMixin, db.Model):
    """
    Modèle utilisateur pour authentification.
    
    Champs:
    - id: Identifiant unique
    - username: Nom d'utilisateur (unique)
    - email: Email (unique)
    - password_hash: Hash sécurisé du mot de passe (jamais le mot de passe brut)
    - created_at: Date de création du compte
    - notes: Relation avec les notes de l'utilisateur
    """
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Relation avec les notes (si user supprimé => ses notes supprimées)
    notes = db.relationship(
        'Note',
        backref='author',
        lazy=True,
        cascade='all, delete-orphan'
    )

    def set_password(self, password):
        """
        Hash et stocke le mot de passe de manière sécurisée.

        Args:
            password: Mot de passe en clair
        """
        # PBKDF2 + salt automatique
        self.password_hash = generate_password_hash(
            password,
            method='pbkdf2:sha256'
        )

    def check_password(self, password):
        """
        Vérifie si le mot de passe fourni correspond au hash stocké.

        Args:
            password: Mot de passe en clair à vérifier

        Returns:
            bool: True si correct
        """
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Note(db.Model):
    """
    Modèle pour les notes de l'utilisateur.

    Champs:
    - id: Identifiant unique
    - title: Titre de la note
    - content: Contenu de la note
    - created_at: Date de création
    - updated_at: Date de dernière modification
    - owner_id: Clé étrangère vers l'utilisateur propriétaire
    - attachments: Fichiers joints à la note
    """
    __tablename__ = 'notes'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False, index=True)
    content = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        index=True
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # Clé étrangère vers l'utilisateur propriétaire
    owner_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )

    def __repr__(self):
        return f'<Note {self.title}>'
