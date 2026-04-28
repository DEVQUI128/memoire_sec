"""
Formulaires avec validation et protection CSRF.
Utilise Flask-WTF et WTForms pour validation côté serveur.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from app.models import User, db
import re


class RegistrationForm(FlaskForm):
    """
    Formulaire d'inscription avec validation sécurisée.
    
    Validations:
    - Username: 3-50 caractères, alphanumérique + underscore
    - Email: Format email valide
    - Password: Minimum 8 caractères, doit contenir majuscule, minuscule et chiffre
    - Confirmation password: Doit correspondre
    """
    
    username = StringField(
        'Nom d\'utilisateur',
        validators=[
            DataRequired(message='Le nom d\'utilisateur est requis'),
            Length(min=3, max=50, message='Le nom d\'utilisateur doit faire entre 3 et 50 caractères')
        ]
    )
    
    email = StringField(
        'Email',
        validators=[
            DataRequired(message='L\'email est requis'),
            Email(message='L\'email doit être valide')
        ]
    )
    
    password = PasswordField(
        'Mot de passe',
        validators=[
            DataRequired(message='Le mot de passe est requis'),
            Length(min=8, message='Le mot de passe doit faire au minimum 8 caractères')
        ]
    )
    
    password_confirm = PasswordField(
        'Confirmer le mot de passe',
        validators=[
            DataRequired(message='La confirmation est requise'),
            EqualTo('password', message='Les mots de passe ne correspondent pas')
        ]
    )
    
    submit = SubmitField('S\'inscrire')
    
    def validate_username(self, field):
        """Valide que l'username est unique et suit le format autorisé."""
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Ce nom d\'utilisateur est déjà utilisé.')
        
        # Autoriser seulement alphanumériques et underscore
        if not re.match(r'^[a-zA-Z0-9_]+$', field.data):
            raise ValidationError('Le nom d\'utilisateur doit contenir seulement des lettres, chiffres et underscores.')
    
    def validate_email(self, field):
        """Valide que l'email est unique."""
        if User.query.filter_by(email=field.data.lower()).first():
            raise ValidationError('Cet email est déjà utilisé.')
    
    def validate_password(self, field):
        """Valide la force du mot de passe."""
        password = field.data
        
        # Minimum une majuscule
        if not re.search(r'[A-Z]', password):
            raise ValidationError('Le mot de passe doit contenir au moins une majuscule.')
        
        # Minimum une minuscule
        if not re.search(r'[a-z]', password):
            raise ValidationError('Le mot de passe doit contenir au moins une minuscule.')
        
        # Minimum un chiffre
        if not re.search(r'[0-9]', password):
            raise ValidationError('Le mot de passe doit contenir au moins un chiffre.')


class LoginForm(FlaskForm):
    """Formulaire de connexion simple."""
    
    username = StringField(
        'Nom d\'utilisateur',
        validators=[DataRequired(message='Le nom d\'utilisateur est requis')]
    )
    
    password = PasswordField(
        'Mot de passe',
        validators=[DataRequired(message='Le mot de passe est requis')]
    )
    
    submit = SubmitField('Se connecter')


class NoteForm(FlaskForm):
    """
    Formulaire pour créer/modifier une note.
    
    Validations:
    - Titre: Requis, max 200 caractères
    - Contenu: Requis, max 5000 caractères
    """
    
    title = StringField(
        'Titre',
        validators=[
            DataRequired(message='Le titre est requis'),
            Length(min=1, max=200, message='Le titre doit faire entre 1 et 200 caractères')
        ]
    )
    
    content = TextAreaField(
        'Contenu',
        validators=[
            DataRequired(message='Le contenu est requis'),
            Length(min=1, max=5000, message='Le contenu doit faire entre 1 et 5000 caractères')
        ]
    )
    
    submit = SubmitField('Sauvegarder')

