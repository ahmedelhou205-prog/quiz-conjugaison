"""
lancer_quiz.py
==============
Lance le quiz ET crée un lien public via ngrok.
Les élèves peuvent accéder depuis n'importe où (internet requis).

PREMIÈRE FOIS UNIQUEMENT :
  1. Créez un compte gratuit sur https://ngrok.com
  2. Copiez votre authtoken depuis https://dashboard.ngrok.com/get-started/your-authtoken
  3. Collez-le ci-dessous à la place de VOTRE_TOKEN_ICI
"""

import subprocess
import sys
import time
import os

# ─── ⚠️ METTEZ VOTRE TOKEN NGROK ICI ────────────────────────────────────────
NGROK_AUTHTOKEN = "VOTRE_TOKEN_ICI"
# ─────────────────────────────────────────────────────────────────────────────

PORT = 8502

def main():
    # 1) Configurer ngrok authtoken
    if NGROK_AUTHTOKEN == "VOTRE_TOKEN_ICI":
        print("=" * 60)
        print("⚠️  TOKEN NGROK MANQUANT !")
        print("=" * 60)
        print("1. Allez sur : https://ngrok.com  (inscription gratuite)")
        print("2. Copiez votre authtoken depuis le dashboard")
        print("3. Ouvrez ce fichier et remplacez VOTRE_TOKEN_ICI")
        print("=" * 60)
        input("Appuyez sur Entrée pour quitter...")
        return

    from pyngrok import ngrok, conf

    conf.get_default().auth_token = NGROK_AUTHTOKEN

    # 2) Lancer Streamlit en arrière-plan
    app_path = os.path.join(os.path.dirname(__file__), "app.py")
    print("🚀 Démarrage du quiz...")
    proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", app_path,
         "--server.port", str(PORT),
         "--server.headless", "true",
         "--server.address", "0.0.0.0"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    time.sleep(4)  # attendre que Streamlit démarre

    # 3) Ouvrir le tunnel ngrok
    print("📡 Création du lien public...")
    tunnel = ngrok.connect(PORT, "http")
    public_url = tunnel.public_url

    print()
    print("=" * 60)
    print("✅  QUIZ EN LIGNE — PARTAGEZ CE LIEN AVEC VOS ÉLÈVES :")
    print()
    print(f"   👉  {public_url}")
    print()
    print("Les élèves peuvent l'ouvrir sur téléphone, tablette ou PC.")
    print("Les résultats s'enregistrent automatiquement ici.")
    print("=" * 60)
    print()
    print("⛔  Appuyez sur Ctrl+C pour arrêter le quiz.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Arrêt du quiz...")
        ngrok.kill()
        proc.terminate()
        print("✅ Quiz arrêté. Au revoir !")

if __name__ == "__main__":
    main()
