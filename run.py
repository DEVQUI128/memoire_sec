#!/usr/bin/env python
"""
Point d'entrée pour lancer l'application Flask.
"""

import os
from app import create_app, db
from app.models import User, Note

# Créer l'application
app = create_app(os.environ.get('FLASK_ENV', 'development'))


@app.shell_context_processor
def make_shell_context():
    """Contexte pour flask shell."""
    return {'db': db, 'User': User, 'Note': Note}


if __name__ == '__main__':
    # Mode développement
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=True,
        use_reloader=True
    )
