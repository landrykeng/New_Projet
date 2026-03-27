import streamlit as st
from pathlib import Path
import base64
import mimetypes
from Authentification import *


import_users_from_excel()
# Configuration de la page
st.set_page_config(
    page_title="Hub Applications INS",
    page_icon="Picture/logo_INS_cameroun.ico",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS personnalisé pour un design moderne et professionnel
st.markdown("""
    <style>
    /* Importation de Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    /* Reset et styles de base */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: #f5f7fa;
    }
    
    /* Masquer les éléments par défaut */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* En-tête vert style INS */
    .top-header {
        background: linear-gradient(90deg, #2d7a5f 0%, #3d9b7a 100%);
        color: white;
        padding: 0.8rem 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: -5rem -5rem 0 -5rem;
        margin-bottom: 0;
    }
    
    .header-left {
        display: flex;
        align-items: center;
        gap: 2rem;
        font-size: 0.95rem;
    }
    
    .header-right {
        display: flex;
        align-items: center;
        gap: 1.5rem;
    }
    
    .header-contact {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .search-box {
        background: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .search-box input {
        border: none;
        outline: none;
        background: transparent;
        color: #333;
    }
    
    .lang-btn {
        color: white;
        text-decoration: none;
        font-weight: 500;
        padding: 0.3rem 0.8rem;
        border-radius: 5px;
        transition: background 0.3s ease;
    }
    
    .lang-btn:hover {
        background: rgba(255,255,255,0.1);
    }
    
    /* Barre de navigation principale */
    .main-nav {
        background: white;
        padding: 1.5rem 2rem;
        margin: 0 -5rem;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 3rem;
    }
    
    .logo-container {
        display: flex;
        align-items: center;
    }
    
    .nav-links {
        display: flex;
        gap: 2rem;
        align-items: center;
    }
    
    .nav-link {
        color: #2d7a5f;
        text-decoration: none;
        font-weight: 500;
        font-size: 1rem;
        transition: color 0.3s ease;
        cursor: pointer;
    }
    
    .nav-link:hover {
        color: #1d5a4f;
    }
    
    /* Container principal */
    .main-container {
        padding: 2rem;
        max-width: 1400px;
        margin: 0 auto;
    }
    
    /* Titre de section */
    .section-title {
        text-align: center;
        color: #2d3748;
        margin-bottom: 3rem;
    }
    
    .section-title h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: #2d7a5f;
    }
    
    .section-title p {
        font-size: 1.1rem;
        color: #718096;
        font-weight: 300;
    }
    
    /* Grille des cartes */
    .cards-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 2rem;
        padding: 1rem;
    }
    
    /* Carte d'application */
    .app-card {
        background: white;
        border-radius: 15px;
        padding: 2.5rem 2rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        position: relative;
        overflow: hidden;
        border: 2px solid transparent;
        animation: fadeInUp 0.6s ease backwards;
    }
    
    .app-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg, #2d7a5f 0%, #3d9b7a 100%);
        transform: scaleX(0);
        transition: transform 0.3s ease;
    }
    
    .app-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 30px rgba(45, 122, 95, 0.15);
        border-color: #2d7a5f;
    }
    
    .app-card:hover::before {
        transform: scaleX(1);
    }
    
    .app-card:active {
        transform: translateY(-4px);
    }
    
    /* Icône de la carte */
    .card-icon {
        font-size: 4rem;
        margin-bottom: 1.5rem;
        display: inline-block;
        transition: transform 0.3s ease;
        position: relative;
    }
    
    .card-icon img {
        width: 80px;
        height: 80px;
        object-fit: contain;
    }
    
    .app-card:hover .card-icon {
        transform: scale(1.1);
    }
    
    /* Titre de la carte */
    .card-title {
        font-size: 1.4rem;
        font-weight: 600;
        color: #2d3748;
        margin-bottom: 0.8rem;
    }
    
    /* Description de la carte */
    .card-description {
        font-size: 0.95rem;
        color: #718096;
        line-height: 1.6;
    }
    
    /* Badge */
    .card-badge {
        position: absolute;
        top: 15px;
        right: 15px;
        background: linear-gradient(135deg, #2d7a5f 0%, #3d9b7a 100%);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        z-index: 2;
    }
    
    /* Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Délai d'animation pour chaque carte */
    .app-card:nth-child(1) { animation-delay: 0.1s; }
    .app-card:nth-child(2) { animation-delay: 0.2s; }
    .app-card:nth-child(3) { animation-delay: 0.3s; }
    .app-card:nth-child(4) { animation-delay: 0.4s; }
    .app-card:nth-child(5) { animation-delay: 0.5s; }
    .app-card:nth-child(6) { animation-delay: 0.6s; }
    
    /* Responsive */
    @media (max-width: 768px) {
        .top-header, .main-nav {
            flex-direction: column;
            gap: 1rem;
        }
        .section-title h1 {
            font-size: 2rem;
        }
        .cards-grid {
            grid-template-columns: 1fr;
            gap: 1.5rem;
        }
    }
    </style>
""", unsafe_allow_html=True)


st.markdown("""
<style>
.app-card-clickable {
    cursor: pointer;
    transition: transform 0.2s, box-shadow 0.2s;
}

.app-card-clickable:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 16px rgba(0,0,0,0.2);
}

/* Style pour rendre le bouton invisible mais fonctionnel */
div[data-testid="column"] button {
    position: relative;
    margin-top: -10px;
    opacity: 0.01;
    height: 30px;
}

div[data-testid="column"] button:hover {
    opacity: 0.1;
}
</style>
""", unsafe_allow_html=True)


# En-tête supérieur vert
st.markdown("""
    <div class="top-header">
        <div class="header-left">
            <div class="header-contact">
                <span>📞</span>
                <span>+(237) 222 22 28 88 ou 222 22 29 98</span>
            </div>
            <div class="header-contact">
                <span>✉️</span>
                <span>contact@ins-cameroun.cm</span>
            </div>
        </div>
        <div class="header-right">
            <div class="search-box">
                <span>🔍</span>
                <input type="text" placeholder="Rechercher" />
            </div>
            <a href="https://folium.streamlit.app" class="lang-btn">English</a>
            <a href="https://folium.streamlit.app" class="lang-btn">Français</a>
        </div>
    </div>
""", unsafe_allow_html=True)

def main():
    #st.write("Autre approche: Au cas ou la première approche ne marche pas, inscrivez vous dans l'onglet connexion ci contre et utiliser vos identifiants pour vous connecter")
    is_authenticated = authentication_system(required_status=["Visiteur", "Utilisateur", "Administrateur"])
    if is_authenticated:
        user=st.session_state.username
        col1, col2 = st.columns([1, 3])

        with col1:
                # Tentative de charger le logo
                if Path("Picture/logo_INS_cameroun.png").exists():
                    st.image("Picture/logo_INS_cameroun.png", width=200)
                else:
                    st.markdown('<div style="font-size: 2rem; color: #2d7a5f; font-weight: bold;">INS</div>', unsafe_allow_html=True)

        with col2:
                st.markdown("""
                    <div style="display: flex; justify-content: flex-end; align-items: center; gap: 2rem; padding-top: 1rem;">
                        <span class="nav-link"> <a href="https://folium.streamlit.app">Statistiques</a></span>
                        <span class="nav-link">Définition & Méthodes</span>
                        <span class="nav-link">Régions</span>
                        <span class="nav-link">À propos</span>
                        <span class="nav-link">Actualités</span>
                        <span class="nav-link">Contact</span>
                    </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.success(f"Bienvenue {user} !", icon="✅")
        # Barre de navigation principale avec logo
        
        tabbs=st.tabs(["Accueil","Administration"])
            
        with tabbs[0]:
            

            # Titre de section
            st.markdown("""
                <div class="section-title">
                    <h1>Plateforme de suivi et monitorage des enquetes et indicateurs de l'INS</h1>
                    <p>Accédez à vos outils statistiques et analytiques</p>
                </div>
            """, unsafe_allow_html=True)

            # Configuration des applications
            def _img_tag(path, w=80, h=80):
                p = Path(path)
                if p.exists():
                    mime = mimetypes.guess_type(p)[0] or "image/png"
                    b64 = base64.b64encode(p.read_bytes()).decode("utf-8")
                    return f'<img src="data:{mime};base64,{b64}" style="width:{w}px; height:{h}px; object-fit:contain;">'
                return None

            apps = [
                {
                    "name": "Cartographie de la MICS 2026",
                    "icon":_img_tag("Picture/carte.jpg", w=200, h=90) or  "🗺️",
                    "description": "Consultez l'evolution de la cartographie de la MICS",
                    "page": "pages/Cartographies_MICS.py",  # Chemin vers votre page Streamlit
                    "badge": "En cours"
                },
                
                {
                    "name": "Enquete MICS 2026",
                    "icon": _img_tag("Picture/Logo_MICS_2026.png", w=120, h=90) or "📊",
                    "description": "Consultez les indicateurs démographiques clés",
                    "page": "pages/MICS 7.py",
                    "badge": "En attente"
                },
                {
                    "name": "ECAM 6",
                    "icon": "📋",
                    "description": "Accédez aux données sur la sixieme enquête camerounaise au près des ménages",
                    "page": "pages/ECAM 6.py",
                    "badge": "En attente"
                },
                
            ]

            # Création de la grille avec colonnes
            cols = st.columns(3)

            for idx, app in enumerate(apps):
                with cols[idx % 3]:
                    badge_html = f'<div class="card-badge">{app["badge"]}</div>' if app["badge"] else ''
                    
                    # Vérifier si c'est une image ou un emoji
                    if app["icon"].endswith(('.jpg', '.jpeg', '.png', '.gif', '.svg')):
                        if Path(app["icon"]).exists():
                            icon_html = f'<img src="data:image/png;base64,{Path(app["icon"]).read_bytes().hex()}" style="width: 80px; height: 80px; object-fit: contain;">'
                        else:
                            icon_html = "📊"  # Emoji par défaut
                    else:
                        icon_html = app["icon"]
                    
                    # Afficher la carte (sans lien cliquable dans le HTML)
                    card_html = f"""
                    <div class="app-card">
                        {badge_html}
                        <div class="card-icon">{icon_html}</div>
                        <div class="card-title">{app['name']}</div>
                        <div class="card-description">{app['description']}</div>
                    </div>
                    """
                    st.markdown(card_html, unsafe_allow_html=True)
                    
                    # Bouton Streamlit pour la navigation
                    if st.button("Accéder", key=f"btn_{idx}", use_container_width=True):
                        st.switch_page(app['page'])

            # Footer
            st.markdown("""
                <div style="text-align: center; color: #718096; margin-top: 4rem; padding: 2rem; border-top: 1px solid #e2e8f0;">
                    <p style="margin: 0;">© 2024 Institut National de la Statistique du Cameroun | Tous droits réservés</p>
                </div>
            """, unsafe_allow_html=True)
        
        with tabbs[1]:
           # Si connecté en tant qu'administrateur, afficher le panneau d'administration
            if st.session_state.get("authenticated") and st.session_state.get("status") == "Administrateur":
                admin_panel()

if __name__ == "__main__":
    main()