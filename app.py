import streamlit as st
import pandas as pd
import os
import hashlib
from datetime import datetime

# ─── Configuration ────────────────────────────────────────────────────────────
RESULTS_FILE = os.path.join(os.path.dirname(__file__), "resultats.csv")
TEACHER_PASSWORD = "prof2024"  # ← غيّر هذه الكلمة السرية إذا أردت

# ─── Questions de conjugaison 6AEP ────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "Conjugue le verbe 'chanter' au présent, à la 3ème personne du singulier :",
        "choices": ["il chante", "il chantes", "il chantez", "il chantent"],
        "answer": "il chante",
        "lecon": "Le présent de l'indicatif",
    },
    {
        "question": "Conjugue le verbe 'finir' au présent, à la 2ème personne du pluriel :",
        "choices": ["vous finissez", "vous finissons", "vous finir", "vous finissent"],
        "answer": "vous finissez",
        "lecon": "Le présent de l'indicatif",
    },
    {
        "question": "Conjugue le verbe 'aller' au futur simple, à la 1ère personne du singulier :",
        "choices": ["j'irai", "j'allais", "j'allé", "j'aille"],
        "answer": "j'irai",
        "lecon": "Le futur simple",
    },
    {
        "question": "Quel est l'imparfait du verbe 'être' à la 1ère personne du pluriel ?",
        "choices": ["nous étions", "nous sommes", "nous serons", "nous soyons"],
        "answer": "nous étions",
        "lecon": "L'imparfait de l'indicatif",
    },
    {
        "question": "Conjugue le verbe 'prendre' au passé composé, à la 3ème personne du pluriel :",
        "choices": ["ils ont pris", "ils ont prendre", "ils ont prendu", "ils ont prendaient"],
        "answer": "ils ont pris",
        "lecon": "Le passé composé",
    },
    {
        "question": "Quel est le participe passé du verbe 'venir' ?",
        "choices": ["venu", "veni", "vendu", "vient"],
        "answer": "venu",
        "lecon": "Le passé composé",
    },
    {
        "question": "Conjugue le verbe 'faire' à l'imparfait, à la 2ème personne du singulier :",
        "choices": ["tu faisais", "tu faises", "tu faisez", "tu faisait"],
        "answer": "tu faisais",
        "lecon": "L'imparfait de l'indicatif",
    },
    {
        "question": "Conjugue le verbe 'voir' au futur simple, à la 3ème personne du pluriel :",
        "choices": ["ils verront", "ils voiront", "ils voyaient", "ils verraient"],
        "answer": "ils verront",
        "lecon": "Le futur simple",
    },
    {
        "question": "Quel auxiliaire utilise-t-on pour conjuguer 'partir' au passé composé ?",
        "choices": ["être", "avoir", "aller", "venir"],
        "answer": "être",
        "lecon": "Le passé composé",
    },
    {
        "question": "Conjugue le verbe 'écrire' au présent, à la 1ère personne du pluriel :",
        "choices": ["nous écrivons", "nous écrivez", "nous écrivent", "nous écrivons"],
        "answer": "nous écrivons",
        "lecon": "Le présent de l'indicatif",
    },
    {
        "question": "Conjugue le verbe 'savoir' au futur simple, à la 2ème personne du singulier :",
        "choices": ["tu sauras", "tu savais", "tu sais", "tu saurais"],
        "answer": "tu sauras",
        "lecon": "Le futur simple",
    },
    {
        "question": "Conjugue le verbe 'mettre' à l'imparfait, à la 3ème personne du singulier :",
        "choices": ["il mettait", "il mets", "il mettra", "il mit"],
        "answer": "il mettait",
        "lecon": "L'imparfait de l'indicatif",
    },
    {
        "question": "Quel est le passé composé de 'naître' à la 1ère personne du singulier ?",
        "choices": ["je suis né(e)", "j'ai né", "je suis nait", "j'ai nait"],
        "answer": "je suis né(e)",
        "lecon": "Le passé composé",
    },
    {
        "question": "Conjugue le verbe 'pouvoir' au présent, à la 3ème personne du pluriel :",
        "choices": ["ils peuvent", "ils pouvons", "ils pouvez", "ils peuves"],
        "answer": "ils peuvent",
        "lecon": "Le présent de l'indicatif",
    },
    {
        "question": "Conjugue le verbe 'vouloir' au futur simple, à la 1ère personne du pluriel :",
        "choices": ["nous voudrons", "nous voulons", "nous vouldrions", "nous veulons"],
        "answer": "nous voudrons",
        "lecon": "Le futur simple",
    },
]

TOTAL = len(QUESTIONS)

# ─── Helpers ──────────────────────────────────────────────────────────────────

def save_result(nom, prenom, score, total):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    note_sur_20 = round(score / total * 20, 2)
    new_row = pd.DataFrame([{
        "Date": now,
        "Nom": nom,
        "Prénom": prenom,
        "Score": f"{score}/{total}",
        "Note /20": note_sur_20,
        "Pourcentage": f"{round(score/total*100)}%",
    }])
    if os.path.exists(RESULTS_FILE):
        df = pd.read_csv(RESULTS_FILE)
        df = pd.concat([df, new_row], ignore_index=True)
    else:
        df = new_row
    df.to_csv(RESULTS_FILE, index=False)


def check_password(pwd):
    return pwd == TEACHER_PASSWORD


def get_mention(note):
    if note >= 18:
        return "🏆 Excellent !"
    elif note >= 15:
        return "🌟 Très bien !"
    elif note >= 12:
        return "👍 Bien"
    elif note >= 10:
        return "✅ Passable"
    else:
        return "📚 À revoir"


# ─── CSS ──────────────────────────────────────────────────────────────────────

def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* ── Fond général ── */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
        color: #fff;
    }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: rgba(255,255,255,0.05) !important;
        border-right: 1px solid rgba(255,255,255,0.1);
    }

    /* ── Carte principale ── */
    .card {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 20px;
        padding: 2.5rem;
        backdrop-filter: blur(12px);
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }

    /* ── Titre hero ── */
    .hero-title {
        text-align: center;
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.3rem;
    }
    .hero-sub {
        text-align: center;
        color: rgba(255,255,255,0.6);
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    /* ── Barre de progression ── */
    .progress-bar-outer {
        background: rgba(255,255,255,0.1);
        border-radius: 50px;
        height: 12px;
        margin: 1rem 0 1.5rem;
    }
    .progress-bar-inner {
        height: 12px;
        border-radius: 50px;
        background: linear-gradient(90deg, #a78bfa, #60a5fa);
        transition: width 0.4s ease;
    }

    /* ── Numéro de question ── */
    .q-num {
        font-size: 0.85rem;
        color: #a78bfa;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 0.5rem;
    }
    .q-text {
        font-size: 1.25rem;
        font-weight: 600;
        color: #fff;
        margin-bottom: 1.5rem;
        line-height: 1.6;
    }
    .lecon-tag {
        display: inline-block;
        background: rgba(167,139,250,0.2);
        border: 1px solid rgba(167,139,250,0.4);
        color: #c4b5fd;
        border-radius: 20px;
        padding: 0.2rem 0.8rem;
        font-size: 0.78rem;
        margin-bottom: 1rem;
    }

    /* ── Résultat ── */
    .result-box {
        text-align: center;
        padding: 2rem;
    }
    .score-circle {
        display: inline-block;
        width: 160px;
        height: 160px;
        border-radius: 50%;
        background: linear-gradient(135deg, #a78bfa, #60a5fa);
        line-height: 160px;
        font-size: 2.8rem;
        font-weight: 800;
        color: #fff;
        box-shadow: 0 0 40px rgba(167,139,250,0.5);
        margin: 1rem auto;
    }
    .mention {
        font-size: 1.5rem;
        font-weight: 700;
        margin: 1rem 0;
    }

    /* ── Boutons Streamlit ── */
    .stButton > button {
        background: linear-gradient(135deg, #a78bfa, #60a5fa) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 1.8rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: opacity 0.2s !important;
    }
    .stButton > button:hover { opacity: 0.85 !important; }

    /* ── Inputs ── */
    .stTextInput input, .stSelectbox select {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        color: #fff !important;
        border-radius: 10px !important;
    }

    /* ── Radio buttons — carte cliquable ── */
    div[data-testid="stRadio"] > label {
        display: block !important;
        background: rgba(255,255,255,0.10) !important;
        border: 1.5px solid rgba(255,255,255,0.25) !important;
        border-radius: 12px !important;
        padding: 0.7rem 1.1rem !important;
        margin-bottom: 0.5rem !important;
        cursor: pointer !important;
        transition: background 0.2s, border-color 0.2s !important;
    }
    div[data-testid="stRadio"] > label:hover {
        background: rgba(167,139,250,0.25) !important;
        border-color: #a78bfa !important;
    }
    div[data-testid="stRadio"] > label[data-checked="true"],
    div[data-testid="stRadio"] > label:has(input:checked) {
        background: rgba(167,139,250,0.35) !important;
        border-color: #a78bfa !important;
    }
    div[data-testid="stRadio"] label p,
    div[data-testid="stRadio"] label span {
        color: #ffffff !important;
        font-size: 1rem !important;
        font-weight: 500 !important;
    }
    /* Cercle radio lui-même */
    div[data-testid="stRadio"] input[type="radio"] {
        accent-color: #a78bfa !important;
    }

    /* ── Tableau ── */
    .stDataFrame { border-radius: 12px; overflow: hidden; }

    /* ── Alerte ── */
    .correct-msg {
        background: rgba(52,211,153,0.15);
        border: 1px solid #34d399;
        border-radius: 12px;
        padding: 0.8rem 1.2rem;
        color: #34d399;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    .wrong-msg {
        background: rgba(248,113,113,0.15);
        border: 1px solid #f87171;
        border-radius: 12px;
        padding: 0.8rem 1.2rem;
        color: #f87171;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)


# ─── Page : Quiz élève ─────────────────────────────────────────────────────────

def page_quiz():
    inject_css()

    st.markdown('<div class="hero-title">📝 Quiz de Conjugaison</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Niveau 6AEP • Conjugaison française</div>', unsafe_allow_html=True)

    # ── Initialisation session ──
    if "step" not in st.session_state:
        st.session_state.step = "info"          # info | quiz | result
        st.session_state.q_index = 0
        st.session_state.score = 0
        st.session_state.answers = []
        st.session_state.nom = ""
        st.session_state.prenom = ""
        st.session_state.show_feedback = False
        st.session_state.last_correct = None

    # ════════════════════════════════════
    #  ÉTAPE 1 : Informations élève
    # ════════════════════════════════════
    if st.session_state.step == "info":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 👋 Bienvenue !")
        st.markdown("Entrez vos informations pour commencer le quiz.")

        col1, col2 = st.columns(2)
        with col1:
            nom = st.text_input("📛 Nom de famille", placeholder="Ex : El Amrani")
        with col2:
            prenom = st.text_input("✏️ Prénom", placeholder="Ex : Youssef")

        st.markdown(f"**Ce quiz comporte {TOTAL} questions** sur la conjugaison française (6AEP).")

        if st.button("🚀 Commencer le Quiz"):
            if not nom.strip() or not prenom.strip():
                st.warning("⚠️ Veuillez entrer votre nom et prénom avant de commencer.")
            else:
                st.session_state.nom = nom.strip()
                st.session_state.prenom = prenom.strip()
                st.session_state.step = "quiz"
                st.session_state.q_index = 0
                st.session_state.score = 0
                st.session_state.answers = []
                st.session_state.show_feedback = False
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # ════════════════════════════════════
    #  ÉTAPE 2 : Questions
    # ════════════════════════════════════
    elif st.session_state.step == "quiz":
        qi = st.session_state.q_index
        q = QUESTIONS[qi]
        progress = qi / TOTAL

        # Barre de progression
        st.markdown(f"""
        <div class="progress-bar-outer">
          <div class="progress-bar-inner" style="width:{progress*100:.0f}%"></div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"**Question {qi+1} / {TOTAL}** &nbsp;|&nbsp; Score : {st.session_state.score} ✅", unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div class="lecon-tag">📖 {q["lecon"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="q-num">Question {qi+1}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="q-text">{q["question"]}</div>', unsafe_allow_html=True)

        # Feedback de la question précédente
        if st.session_state.show_feedback and st.session_state.last_correct is not None:
            if st.session_state.last_correct:
                st.markdown('<div class="correct-msg">✅ Bonne réponse ! Bravo !</div>', unsafe_allow_html=True)
            else:
                last_ans = st.session_state.answers[-1]
                st.markdown(
                    f'<div class="wrong-msg">❌ Mauvaise réponse. La bonne réponse était : <strong>{last_ans["correct"]}</strong></div>',
                    unsafe_allow_html=True
                )

        choice = st.radio("Choisissez votre réponse :", q["choices"], key=f"q_{qi}", index=None)

        if st.button("✅ Valider la réponse", key=f"btn_{qi}"):
            if choice is None:
                st.warning("⚠️ Choisissez une réponse avant de valider.")
            else:
                correct = (choice == q["answer"])
                if correct:
                    st.session_state.score += 1
                st.session_state.answers.append({
                    "question": q["question"],
                    "your_answer": choice,
                    "correct": q["answer"],
                    "is_correct": correct,
                })
                st.session_state.show_feedback = True
                st.session_state.last_correct = correct

                if qi + 1 >= TOTAL:
                    # Sauvegarde et passage aux résultats
                    save_result(
                        st.session_state.nom,
                        st.session_state.prenom,
                        st.session_state.score,
                        TOTAL,
                    )
                    st.session_state.step = "result"
                else:
                    st.session_state.q_index += 1
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    # ════════════════════════════════════
    #  ÉTAPE 3 : Résultats
    # ════════════════════════════════════
    elif st.session_state.step == "result":
        score = st.session_state.score
        note20 = round(score / TOTAL * 20, 2)
        mention = get_mention(note20)

        st.markdown('<div class="card result-box">', unsafe_allow_html=True)
        st.markdown(f"## 🎉 Bravo, {st.session_state.prenom} !")
        st.markdown(f'<div class="score-circle">{note20}/20</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="mention">{mention}</div>', unsafe_allow_html=True)
        st.markdown(f"**{score} bonnes réponses sur {TOTAL}** — {round(score/TOTAL*100)}%")
        st.markdown('</div>', unsafe_allow_html=True)

        # Détail réponses
        with st.expander("📋 Voir le détail de mes réponses"):
            for i, ans in enumerate(st.session_state.answers):
                icon = "✅" if ans["is_correct"] else "❌"
                st.markdown(f"**{icon} Q{i+1}**: {ans['question']}")
                st.markdown(f"- Votre réponse : `{ans['your_answer']}`")
                if not ans["is_correct"]:
                    st.markdown(f"- Bonne réponse : `{ans['correct']}`")
                st.markdown("---")

        if st.button("🔄 Recommencer le quiz"):
            for k in ["step", "q_index", "score", "answers", "nom", "prenom", "show_feedback", "last_correct"]:
                if k in st.session_state:
                    del st.session_state[k]
            st.rerun()


# ─── Page : Tableau de bord professeur ────────────────────────────────────────

def page_teacher():
    inject_css()

    st.markdown('<div class="hero-title">🧑‍🏫 Espace Professeur</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Tableau de bord • Quiz Conjugaison 6AEP</div>', unsafe_allow_html=True)

    if "teacher_auth" not in st.session_state:
        st.session_state.teacher_auth = False

    if not st.session_state.teacher_auth:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🔐 Connexion Professeur")
        pwd = st.text_input("Mot de passe :", type="password", placeholder="Entrez le mot de passe...")
        if st.button("Se connecter"):
            if check_password(pwd):
                st.session_state.teacher_auth = True
                st.rerun()
            else:
                st.error("❌ Mot de passe incorrect.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    # ── Dashboard ──
    st.success("✅ Connecté en tant que professeur")

    if not os.path.exists(RESULTS_FILE):
        st.info("ℹ️ Aucun résultat enregistré pour le moment.")
        return

    df = pd.read_csv(RESULTS_FILE)

    # Stats globales
    col1, col2, col3, col4 = st.columns(4)
    avg = df["Note /20"].mean()
    col1.metric("👥 Élèves", len(df))
    col2.metric("📊 Moyenne /20", f"{avg:.2f}")
    col3.metric("🏆 Meilleure note", f"{df['Note /20'].max():.2f}")
    col4.metric("📉 Note la plus basse", f"{df['Note /20'].min():.2f}")

    st.markdown("---")

    # Tableau des résultats
    st.markdown("### 📋 Résultats de tous les élèves")

    # Couleur selon la note
    def color_note(val):
        if val >= 15:
            return "background-color: rgba(52,211,153,0.3); color: #34d399"
        elif val >= 10:
            return "background-color: rgba(251,191,36,0.3); color: #fbbf24"
        else:
            return "background-color: rgba(248,113,113,0.3); color: #f87171"

    styled = df.style.applymap(color_note, subset=["Note /20"])
    st.dataframe(styled, use_container_width=True)

    # Distribution des notes
    st.markdown("### 📈 Distribution des notes")
    import json

    bins = {"Excellent (≥18)": 0, "Très bien (15-17)": 0, "Bien (12-14)": 0, "Passable (10-11)": 0, "À revoir (<10)": 0}
    for n in df["Note /20"]:
        if n >= 18:    bins["Excellent (≥18)"] += 1
        elif n >= 15:  bins["Très bien (15-17)"] += 1
        elif n >= 12:  bins["Bien (12-14)"] += 1
        elif n >= 10:  bins["Passable (10-11)"] += 1
        else:          bins["À revoir (<10)"] += 1

    chart_df = pd.DataFrame({"Mention": list(bins.keys()), "Élèves": list(bins.values())})
    st.bar_chart(chart_df.set_index("Mention"))

    # Export CSV
    st.markdown("---")
    csv_data = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="⬇️ Télécharger les résultats (CSV)",
        data=csv_data,
        file_name="resultats_conjugaison_6aep.csv",
        mime="text/csv",
    )

    # Déconnexion
    st.markdown("---")
    if st.button("🚪 Se déconnecter"):
        st.session_state.teacher_auth = False
        st.rerun()


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    st.set_page_config(
        page_title="Quiz Conjugaison 6AEP",
        page_icon="📝",
        layout="centered",
        initial_sidebar_state="expanded",
    )

    with st.sidebar:
        st.markdown("## 📝 Quiz Conjugaison")
        st.markdown("**Niveau : 6AEP**")
        st.markdown("---")
        page = st.radio(
            "Navigation :",
            ["🎓 Quiz Élève", "🧑‍🏫 Espace Professeur"],
            key="nav",
        )
        st.markdown("---")
        st.markdown("**Leçons couvertes :**")
        st.markdown("• Le présent de l'indicatif")
        st.markdown("• L'imparfait de l'indicatif")
        st.markdown("• Le passé composé")
        st.markdown("• Le futur simple")
        st.markdown("---")
        # ── Partage réseau ──
        import socket
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        except Exception:
            local_ip = "192.168.1.2"
        st.markdown("### 📡 Partager avec les élèves")
        st.markdown(
            f"""
**Si tous sur le même WiFi :**  
🔗 `http://{local_ip}:8502`

Partagez ce lien avec vos élèves. Ils peuvent l'ouvrir sur leur téléphone ou tablette.
"""
        )
        st.markdown("---")
        st.caption("© Quiz Conjugaison 6AEP")

    if page == "🎓 Quiz Élève":
        page_quiz()
    else:
        page_teacher()


if __name__ == "__main__":
    main()
