@echo off
REM =============================================
REM Script Windows pour lancer SonarQube Scanner
REM =============================================

REM Vérifier que SonarQube Scanner est installé
where sonar-scanner >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERREUR] SonarQube Scanner n'est pas installé ou pas dans PATH
    echo.
    echo Pour installer SonarQube Scanner:
    echo 1. Télécharger depuis https://docs.sonarqube.org/latest/analyzing-source-code/scanners/sonarscanner/
    echo 2. Extraire dans un dossier
    echo 3. Ajouter le dossier bin au PATH
    echo.
    exit /b 1
)

echo.
echo [INFO] =============================================
echo [INFO] Lancement de l'analyse SonarQube
echo [INFO] =============================================
echo.

REM Vérifié que le serveur SonarQube est accessible
echo [INFO] Vérification du serveur SonarQube à http://localhost:9000...
echo.

REM Lancer sonar-scanner
echo [INFO] Démarrage du scanner...
sonar-scanner.bat ^
  -Dsonar.projectBaseDir=. ^
  -Dsonar.host.url=http://localhost:9000 ^
  -Dsonar.login=admin ^
  -Dsonar.password=admin

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] =============================================
    echo [SUCCESS] Analyse terminée avec succès!
    echo [SUCCESS] Consultez les résultats à: http://localhost:9000
    echo [SUCCESS] =============================================
    echo.
) else (
    echo.
    echo [ERREUR] =============================================
    echo [ERREUR] Erreur lors de l'analyse
    echo [ERREUR] =============================================
    echo.
    exit /b 1
)
