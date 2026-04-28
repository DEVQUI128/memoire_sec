"""
Utilitaires de sécurité pour l'application.
Fonctions pour valider entrées, gérer erreurs, etc.
"""

from functools import wraps
from flask import abort, flash, redirect, url_for
from flask_login import current_user
from markupsafe import escape


def login_required_custom(f):
    """
    Décorateur personnalisé pour vérifier que l'utilisateur est connecté.
    Redirige vers login si non authentifié.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Vous devez être connecté pour accéder à cette page.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


def check_note_ownership(note, user):
    """
    Vérifie que l'utilisateur est propriétaire de la note.
    
    Args:
        note: Objet Note de la base de données
        user: Utilisateur courant
        
    Returns:
        bool: True si l'utilisateur est propriétaire
        
    Raises:
        403 Forbidden: Si l'utilisateur n'est pas propriétaire
    """
    if note.owner_id != user.id:
        abort(403)
    return True


def sanitize_input(data, max_length=None):
    """
    Nettoie les entrées utilisateur (protection XSS).
    
    Args:
        data: Données à nettoyer
        max_length: Longueur maximale après nettoyage
        
    Returns:
        str: Données nettoyées
    """
    if not isinstance(data, str):
        return data
    
    # Utiliser escape de markupsafe pour échapper les caractères spéciaux
    cleaned = escape(data)
    
    if max_length and len(cleaned) > max_length:
        cleaned = cleaned[:max_length]
    
    return str(cleaned)


def validate_username(username, min_length=3, max_length=50):
    """
    Valide le format d'un username.
    
    Args:
        username: Nom d'utilisateur à valider
        min_length: Longueur minimale
        max_length: Longueur maximale
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not username or not isinstance(username, str):
        return False, "Username invalide"
    
    if len(username) < min_length or len(username) > max_length:
        return False, f"Username doit faire entre {min_length} et {max_length} caractères"
    
    # Seulement alphanumérique et underscore
    import re
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "Username doit contenir seulement des lettres, chiffres et underscores"
    
    return True, ""


def validate_email(email, max_length=120):
    """
    Valide le format d'un email.
    
    Args:
        email: Email à valider
        max_length: Longueur maximale
        
    Returns:
        tuple: (is_valid, error_message)
    """
    import re
    
    if not email or not isinstance(email, str):
        return False, "Email invalide"
    
    if len(email) > max_length:
        return False, f"Email trop long (max {max_length} caractères)"
    
    # Pattern email basique
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        return False, "Format d'email invalide"
    
    return True, ""


def validate_password_strength(password, min_length=8):
    """
    Valide la force d'un mot de passe.
    
    Args:
        password: Mot de passe à valider
        min_length: Longueur minimale
        
    Returns:
        tuple: (is_valid, error_message)
    """
    import re
    
    if not password or not isinstance(password, str):
        return False, "Mot de passe invalide"
    
    if len(password) < min_length:
        return False, f"Mot de passe doit faire au minimum {min_length} caractères"
    
    if not re.search(r'[A-Z]', password):
        return False, "Mot de passe doit contenir une majuscule"
    
    if not re.search(r'[a-z]', password):
        return False, "Mot de passe doit contenir une minuscule"
    
    if not re.search(r'[0-9]', password):
        return False, "Mot de passe doit contenir un chiffre"
    
    return True, ""
