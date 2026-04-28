/**
 * 📝 NOTES - JavaScript Principal
 * Gestion des interactions côté client
 */

// ====================================================
// Constantes
// ====================================================

const ALERT_DURATION = 5000;
const FADE_DURATION = 300;

// ====================================================
// Utilitaires
// ====================================================

function hideElement(element) {
    if (!element) {
        return;
    }

    element.style.transition = "opacity 0.3s ease";
    element.style.opacity = "0";

    setTimeout(() => {
        element.style.display = "none";
    }, FADE_DURATION);
}

function removeElement(element) {
    if (!element) {
        return;
    }

    element.style.transition = "opacity 0.3s ease";
    element.style.opacity = "0";

    setTimeout(() => {
        element.remove();
    }, FADE_DURATION);
}

// ====================================================
// Fermeture des alertes
// ====================================================

function initAlerts() {
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach((alertBox) => {
        setTimeout(() => {
            hideElement(alertBox);
        }, ALERT_DURATION);
    });

    const closeButtons = document.querySelectorAll(".alert-close");

    closeButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const parentAlert = button.closest(".alert");

            if (parentAlert) {
                parentAlert.style.display = "none";
            }
        });
    });
}

// ====================================================
// Confirmation de suppression
// ====================================================

function confirmDelete(
    message = "Êtes-vous sûr de vouloir supprimer cet élément ?"
) {
    return confirm(message);
}

// ====================================================
// Validation de formulaires
// ====================================================

function validateNoteForm() {
    const title = document.querySelector('input[name="title"]');
    const content = document.querySelector('textarea[name="content"]');

    if (title?.value.trim().length === 0) {
        alert("Le titre ne peut pas être vide");
        return false;
    }

    if (content?.value.trim().length === 0) {
        alert("Le contenu ne peut pas être vide");
        return false;
    }

    return true;
}

// ====================================================
// Notifications utilisateur
// ====================================================

function showNotification(message, type = "info") {
    const alertDiv = document.createElement("div");

    alertDiv.className = `alert alert-${type}`;
    alertDiv.innerHTML = `
        <div class="alert-container">
            ${message}
            <button class="alert-close" type="button">&times;</button>
        </div>
    `;

    const navbar = document.querySelector(".navbar");

    if (navbar?.parentNode) {
        navbar.parentNode.insertBefore(alertDiv, navbar.nextSibling);
    } else {
        document.body.insertBefore(alertDiv, document.body.firstChild);
    }

    const closeButton = alertDiv.querySelector(".alert-close");

    closeButton?.addEventListener("click", () => {
        removeElement(alertDiv);
    });

    setTimeout(() => {
        removeElement(alertDiv);
    }, ALERT_DURATION);
}

// ====================================================
// Format de texte
// ====================================================

function truncateText(text, maxLength = 100) {
    if (text.length > maxLength) {
        return `${text.substring(0, maxLength)}...`;
    }

    return text;
}

// ====================================================
// Gestion clavier
// ====================================================

function initKeyboardShortcuts() {
    document.addEventListener("keydown", (event) => {
        if ((event.ctrlKey || event.metaKey) && event.key === "s") {
            event.preventDefault();

            const form = document.querySelector("form");
            const submitButton = form?.querySelector(
                'button[type="submit"]'
            );

            if (form && submitButton) {
                form.submit();
            }
        }

        if (event.key === "Escape") {
            // Réservé pour futures modales
        }
    });
}

// ====================================================
// Animations UI
// ====================================================

function injectAnimations() {
    const style = document.createElement("style");

    style.textContent = `
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
    `;

    document.head.appendChild(style);
}

function animateCards() {
    const cards = document.querySelectorAll(
        ".note-card, .feature-card, .card"
    );

    cards.forEach((card, index) => {
        card.style.animation =
            `fadeInUp 0.5s ease ${index * 0.1}s forwards`;
        card.style.opacity = "0";
    });
}

// ====================================================
// Sécurité - Validation côté client
// ====================================================

function validateUsername(username) {
    if (!username || username.length < 3 || username.length > 50) {
        return false;
    }

    return /^\w+$/.test(username);
}

function validateEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function validatePasswordStrength(password) {
    if (password.length < 8) {
        return {
            valid: false,
            reason: "Minimum 8 caractères"
        };
    }

    if (!/[A-Z]/.test(password)) {
        return {
            valid: false,
            reason: "Doit contenir une majuscule"
        };
    }

    if (!/[a-z]/.test(password)) {
        return {
            valid: false,
            reason: "Doit contenir une minuscule"
        };
    }

    if (!/\d/.test(password)) {
        return {
            valid: false,
            reason: "Doit contenir un chiffre"
        };
    }

    return { valid: true };
}

// ====================================================
// Formulaire inscription
// ====================================================

function initRegistrationForm() {
    const registrationForm = document.querySelector("form");

    if (
        !registrationForm ||
        !globalThis.location.pathname.includes("register")
    ) {
        return;
    }

    const passwordInput = registrationForm.querySelector(
        'input[name="password"]'
    );

    if (passwordInput) {
        passwordInput.addEventListener("input", () => {
            validatePasswordStrength(passwordInput.value);
        });
    }
}

// ====================================================
// Initialisation globale
// ====================================================

document.addEventListener("DOMContentLoaded", () => {
    initAlerts();
    initKeyboardShortcuts();
    injectAnimations();
    animateCards();
    initRegistrationForm();
});