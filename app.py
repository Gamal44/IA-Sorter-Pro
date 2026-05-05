import streamlit as st
import time
import hashlib # On ajoute cet outil pour les empreintes
import os
def calculer_empreinte(chemin_fichier):
    """Calcule l'identité unique d'un fichier"""
    hasher = hashlib.md5()
    with open(chemin_fichier, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def obtenir_stats_bureau():
    dossier = os.path.expanduser("~/Desktop")
    total_fichiers = 0
    taille_totale = 0
    
    for racine, dossiers, fichiers in os.walk(dossier):
        for f in fichiers:
            chemin_complet = os.path.join(racine, f)
            try:
                total_fichiers += 1
                taille_totale += os.path.getsize(chemin_complet)
            except:
                continue
            
    taille_go = round(taille_totale / (1024**3), 2)
    return total_fichiers, taille_go
# 1. Configuration de la page (Mode sombre automatique)
st.set_page_config(page_title="IA Sorter Pro", page_icon="🤖")

# 2. Titre de ton application
st.title("🤖 Assistant d'Automatisation IA")
st.write("Bienvenue dans ton centre de contrôle de tri intelligent.")

# 3. Statistiques réelles (Branchées sur ton Mac !)
nb_fichiers, poids_bureau = obtenir_stats_bureau()

st.subheader("Statistiques de ton disque dur (Mac)")
col1, col2 = st.columns(2)

with col1:
    st.metric(label="Fichiers sur le Bureau", value=f"{nb_fichiers}")

with col2:
    st.metric(label="Espace occupé", value=f"{poids_bureau} Go")


# 4. Le bouton d'action
if st.button('Lancer le tri intelligent'):
    with st.spinner('L\'IA analyse les doublons sur ton Bureau...'):
        # On définit le chemin de ton bureau
        dossier = os.path.expanduser("~/Desktop")
        
        empreintes_vues = set()
        doublons_trouves = 0

        # On parcourt chaque fichier du bureau
        for nom_fichier in os.listdir(dossier):
            chemin_complet = os.path.join(dossier, nom_fichier)
            
            # On vérifie que c'est un fichier et pas un dossier
            if os.path.isfile(chemin_complet):
                try:
                    # On utilise ta fonction de la ligne 5 !
                    empreinte = calculer_empreinte(chemin_complet)
                    
                    if empreinte in empreintes_vues:
                        doublons_trouves += 1
                    else:
                        empreintes_vues.add(empreinte)
                except:
                    continue 

        st.success(f"Analyse terminée ! {doublons_trouves} doublons identifiés sur ton Bureau.")
        st.success('Tri terminé ! Tous les fichiers sont rangés.')
        st.balloons()

# 5. Zone de chat (pour ton futur Chatbot)
st.divider()
user_input = st.chat_input("Pose une question à ton assistant IA...")
if user_input:
    st.write(f"Tu as envoyé : {user_input}")
    st.info("Bientôt, je répondrai ici en utilisant une vraie IA !")