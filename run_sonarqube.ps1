# =============================================
# Script PowerShell pour lancer SonarQube Scanner
# =============================================

param(
    [string]$Token = "admin",
    [string]$ServerUrl = "http://localhost:9000"
)

Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host "Lancement de l'analyse SonarQube" -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier que sonar-scanner est disponible
$sonarscanner = Get-Command sonar-scanner -ErrorAction SilentlyContinue

if (-not $sonarscanner) {
    Write-Host "[ERREUR] SonarQube Scanner n'est pas installé ou pas dans PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "Pour installer SonarQube Scanner:" -ForegroundColor Yellow
    Write-Host "1. Télécharger depuis https://docs.sonarqube.org/latest/analyzing-source-code/scanners/sonarscanner/" -ForegroundColor Yellow
    Write-Host "2. Extraire dans un dossier" -ForegroundColor Yellow
    Write-Host "3. Ajouter le dossier bin au PATH" -ForegroundColor Yellow
    Write-Host ""
    exit 1
}

# Vérifier la connectivité au serveur
Write-Host "[INFO] Vérification du serveur SonarQube à $ServerUrl..." -ForegroundColor Blue
try {
    $response = Invoke-WebRequest -Uri "$ServerUrl/api/system/status" -ErrorAction Stop
    Write-Host "[OK] Serveur SonarQube accessible" -ForegroundColor Green
}
catch {
    Write-Host "[ERREUR] Impossible de joindre le serveur SonarQube" -ForegroundColor Red
    Write-Host "Assurez-vous que SonarQube est démarré sur $ServerUrl" -ForegroundColor Yellow
    Write-Host ""
    exit 1
}

# Lancer l'analyse
Write-Host ""
Write-Host "[INFO] Démarrage de l'analyse..." -ForegroundColor Blue
Write-Host ""

& sonar-scanner `
    -Dsonar.projectBaseDir="." `
    -Dsonar.host.url="$ServerUrl" `
    -Dsonar.login="$Token"

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "=============================================" -ForegroundColor Green
    Write-Host "✓ Analyse terminée avec succès!" -ForegroundColor Green
    Write-Host "=============================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Consultez les résultats à: $ServerUrl" -ForegroundColor Green
    Write-Host ""
}
else {
    Write-Host ""
    Write-Host "=============================================" -ForegroundColor Red
    Write-Host "✗ Erreur lors de l'analyse" -ForegroundColor Red
    Write-Host "=============================================" -ForegroundColor Red
    Write-Host ""
    exit 1
}
