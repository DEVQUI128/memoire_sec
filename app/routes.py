"""
Routes de l'application.
Endpoints pour authentification et gestion des notes.
Implémente contrôle d'accès et validation sécurisée.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.models import db, User, Note
from app.forms import RegistrationForm, LoginForm, NoteForm
from app.security import check_note_ownership
from urllib.parse import urlparse

# =============================================
# CONSTANTES
# =============================================

ROUTE_DASHBOARD = "main.dashboard"
ROUTE_LOGIN = "auth.login"
ROUTE_VIEW_NOTE = "notes.view_note"


# =============================================
# FONCTIONS UTILITAIRES
# =============================================

def safe_redirect(target):
    """
    Empêche open redirect.
    """
    if not target:
        return redirect(url_for(ROUTE_DASHBOARD))

    parsed = urlparse(target)

    if not parsed.netloc and target.startswith("/"):
        return redirect(target)

    return redirect(url_for(ROUTE_DASHBOARD))


# =============================================
# BLUEPRINT AUTH
# =============================================

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for(ROUTE_DASHBOARD))

    form = RegistrationForm()

    if form.validate_on_submit():
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.lower().strip()
        )

        user.set_password(form.password.data)

        try:
            db.session.add(user)
            db.session.commit()

            flash("Inscription réussie. Connectez-vous.", "success")
            return redirect(url_for(ROUTE_LOGIN))

        except Exception:
            db.session.rollback()
            flash("Erreur lors de l'inscription.", "danger")

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for(ROUTE_DASHBOARD))

    form = LoginForm()

    if form.validate_on_submit():
        username = form.username.data.strip()

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(form.password.data):
            login_user(user)

            flash(f"Bienvenue {user.username}.", "success")

            next_page = request.args.get("next")
            return safe_redirect(next_page)

        flash("Identifiants invalides.", "danger")

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    flash("Déconnecté avec succès.", "info")
    return redirect(url_for(ROUTE_LOGIN))


# =============================================
# BLUEPRINT NOTES
# =============================================

notes_bp = Blueprint("notes", __name__)


@notes_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_note():
    form = NoteForm()

    if form.validate_on_submit():
        note = Note(
            title=form.title.data.strip(),
            content=form.content.data.strip(),
            owner_id=current_user.id
        )

        try:
            db.session.add(note)
            db.session.commit()

            flash("Note créée.", "success")
            return redirect(url_for(ROUTE_DASHBOARD))

        except Exception:
            db.session.rollback()
            flash("Erreur création note.", "danger")

    return render_template("notes/create.html", form=form)


@notes_bp.route("/<int:note_id>", methods=["GET"])
@login_required
def view_note(note_id):
    note = Note.query.get_or_404(note_id)
    check_note_ownership(note, current_user)

    return render_template("notes/view.html", note=note)


@notes_bp.route("/<int:note_id>/edit", methods=["GET", "POST"])
@login_required
def edit_note(note_id):
    note = Note.query.get_or_404(note_id)
    check_note_ownership(note, current_user)

    form = NoteForm()

    if form.validate_on_submit():
        note.title = form.title.data.strip()
        note.content = form.content.data.strip()

        try:
            db.session.commit()

            flash("Note modifiée.", "success")
            return redirect(url_for(ROUTE_VIEW_NOTE, note_id=note.id))

        except Exception:
            db.session.rollback()
            flash("Erreur modification.", "danger")

    if request.method == "GET":
        form.title.data = note.title
        form.content.data = note.content

    return render_template("notes/edit.html", form=form, note=note)


@notes_bp.route("/<int:note_id>/delete", methods=["POST"])
@login_required
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)
    check_note_ownership(note, current_user)

    try:
        db.session.delete(note)
        db.session.commit()

        flash("Note supprimée.", "success")

    except Exception:
        db.session.rollback()
        flash("Erreur suppression.", "danger")

    return redirect(url_for(ROUTE_DASHBOARD))




# =============================================
# BLUEPRINT MAIN
# =============================================

main_bp = Blueprint("main", __name__)


@main_bp.route("/", methods=["GET"])
def home():
    if current_user.is_authenticated:
        return redirect(url_for(ROUTE_DASHBOARD))

    return redirect(url_for(ROUTE_LOGIN))


@main_bp.route("/search", methods=["GET"])
@login_required
def search():
    query = request.args.get("q", "").strip()
    
    if not query:
        return redirect(url_for(ROUTE_DASHBOARD))
    
    # Recherche dans les titres et contenus des notes de l'utilisateur
    notes = (
        Note.query
        .filter_by(owner_id=current_user.id)
        .filter(
            (Note.title.ilike(f"%{query}%")) | 
            (Note.content.ilike(f"%{query}%"))
        )
        .order_by(Note.created_at.desc())
        .all()
    )
    
    return render_template(
        "dashboard.html",
        notes=notes,
        search_query=query,
        is_search=True
    )


@main_bp.route("/dashboard", methods=["GET"])
@login_required
def dashboard():
    notes = (
        Note.query
        .filter_by(owner_id=current_user.id)
        .order_by(Note.created_at.desc())
        .all()
    )

    return render_template(
        "dashboard.html",
        notes=notes,
        user=current_user,
        is_search=False,
        search_query=None
    )