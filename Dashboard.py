import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from Authentification import *
from Fonction import *
from my_fonction import *
from streamlit_echarts import st_echarts

#---------------------------------CONFIGURATION DE LA PAGE---------------------------------#
# Configuration de la page
st.set_page_config(
    page_title="Tableau de Bord collecte CHEQUE SANTE",
    layout="wide",
    page_icon="Picture/logo_INS_cameroun.ico"
)



#===========================IMPORTATION DES DONNEES=====================================
# IMPORTATION DES DONNES
#@st.cache_data
def load_data():
    map_dict={'Ngo Ketunjia':"Ngo Ketundja",
    'Mbam et Kim':'Mbam Et Kim',
    'Lekié':"Lekie",
    'Océan':'Ocean',
    'Diamaré':"Diamare",
    'Hauts Plateaux':'Hauts-Plateaux',
    'Bénoué':'Benoue',
    'Mefou et Afamba':'Mefou Et Afamba',
    'Haut Nkam':'Haut-Nkam',
    'Boumba et Ngoko':'Boumba Et Ngoko',
    'Dja et Lobo':'Dja Et Lobo',
    'Ndé':'Nde',
    "Nyong et So'o":"Nyong Et So'O",
    'Mbéré':'Mbere',
    'Logone et Chari':'Logone Et Chari',
    'Mefou et Akono':'Mefou Et Akono',
    'Nyong et Mfoumou':'Nyong Et Mfoumou',
    'Nyong et Kéllé':'Nyong Ekele',
    'Faro et Déo':'Faro Et Deo',
    'Mayo Banyo':'Mayo-Banyo',
    'Mbam et Inoubou':'Mbam Et Inoubou',
    'Vallée du Ntem':'Vallée Du Ntem',
    'Koupé Manengouba':'Kupe Manengouba',
    'Koung Khi':'Koung-Khi',
    'Lom et Djerem':'Lom Et Djerem'}

    data=pd.read_csv("Data/Data.csv")
    shp_cmr_dep=gpd.read_file("Cartes/gadm41_CMR_2.shp")
    shp_cmr_dep=shp_cmr_dep[["NAME_2","geometry"]]
    shp_cmr_dep["NAME_2"]=shp_cmr_dep["NAME_2"].replace(map_dict)
    
    shp_reg=gpd.read_file("Cartes/Region_Yde_Dla.shp")
    shp_reg=shp_reg[["NAME_1_2","geometry"]]
    shp_reg["NAME_1_2"]=shp_reg["NAME_1_2"].str.upper()
    shp_reg["NAME_1_2"]=shp_reg["NAME_1_2"].replace({"EXTRÃªME-NORD":"EXTREME-NORD"})
    
    
    
    #geo_data_reg=data.merge(shp_reg, right_on="NAME_1_2", left_on="dwl_region")
    #geo_data_reg=geo_data_reg.drop(columns=["NAME_1_2"])
    
    #geo_data=data.merge(shp_cmr, right_on="NAME_2", left_on="dwl_district")
    #geo_data=geo_data.drop(columns=["NAME_2"])
    
    return data, shp_cmr_dep, shp_reg

geo_data, df_shp, df_shp_reg =load_data()

#===========================================================================================
# CSS personnalisé pour un design ultra-moderne
load_css("style.css")
#st.markdown("", unsafe_allow_html=True)

def main():
    #st.write("Autre approche: Au cas ou la première approche ne marche pas, inscrivez vous dans l'onglet connexion ci contre et utiliser vos identifiants pour vous connecter")
        is_authenticated = authentication_system(required_status=["Visiteur", "Utilisateur", "Administrateur"])
        if is_authenticated:
            user=st.session_state.username
            st.success(f"Bienvenue {user} ! Vous êtes connecté en tant qu'Enquêteur.", icon="✅")

            # Sidebar élégante avec menu de navigation
            with st.sidebar:
                # Logo/Icône en haut
                st.markdown("""
                    <div style='text-align: center; padding: 20px 0;'>
                        <div style='background: linear-gradient(135deg, #f39c12 0%, #e67e22 100%); 
                                    width: 200px; height: 80px; margin: 0 auto; border-radius: 15px;
                                    display: flex; align-items: center; justify-content: center;
                                    box-shadow: 0 4px 15px rgba(0,0,0,0.3);'>
                            <span style='font-size: 30px;'>SUIVI</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                update=st.button("Mettre à jour le tableau de bord")
                if update:
                    upgrade_data()
                    
                #st.info("Si vous êtes sur PC, ajuster le zoom de votre navigateur à 80% pour une meilleure expérience visuelle. (ctrl + -)", icon="ℹ️")
                #st.success("Dernière mise à jour des données : {}".format(date_update.strftime('%d/%m/%Y %H:%M:%S')), icon="✅")
                st.markdown("---")
            # Titre principal
            
            st.markdown("""
                <div class="top-header">
                    <div class="header-left">
                        <div class="header-contact">
                            <span> <marquee> <b>📊 Tableau de bord de la DE SUIVI ET MONITORING </b></marquee></span>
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

            # Barre de navigation principale avec logo
            col1, col2, col3 = st.columns([1, 3, 1])

            with col1:
                # Tentative de charger le logo
                if Path("Picture/logo_INS_cameroun.png").exists():
                    st.image("Picture/logo_INS_cameroun.png", width=200)
                else:
                    st.markdown('<div style="font-size: 2rem; color: #2d7a5f; font-weight: bold;">INS</div>', unsafe_allow_html=True)
            with col3:
                # Tentative de charger le logo FOSA
                if Path("Picture/logo_INS_cameroun.png").exists():
                    st.image("Picture/logo_INS_cameroun.png", width=200)
                else:
                    st.markdown('<div style="font-size: 2rem; color: #2d7a5f; font-weight: bold;">FOSA</div>', unsafe_allow_html=True)
            
            with col2:
                st.write(" ")
                st.info("Si vous êtes sur PC, ajuster le zoom de votre navigateur à 80% pour une meilleure expérience visuelle. (ctrl + -)", icon="ℹ️")
                st.success(f"Dernière mise à jour effectuée avec succès le   {datetime.now().strftime('%d/%m/%Y, %H:%M:%S')}")
            #af

            #st.success(f"Dernière mise à jour effectuée avec succès à {datetime.now().strftime('%d/%m/%Y, %H:%M:%S')}")
            #st.session_state.last_update=datetime.now().strftime('%d/%m/%Y, %H:%M:%S')

            tab_=st.tabs(["**Progression**",
                        "**Tendance des indicateurs**",
                        "**Espace superviseur**"])



            #==============ONGLET INDICATEURS==========================
            
            
            
            with tab_[0]:
                col_metric=st.columns(3)
                with col_metric[0]:
                    str_hab=geo_data[geo_data["str_landmark_hab"]=="YES"]
                    str_hab=str_hab.drop_duplicates(subset="str_id")
                    display_metric(label="Total Structure", value=len(geo_data["str_id"].unique()), delta=len(str_hab), delta_label="habited", border_color="#3b82f6")
                
                with col_metric[1]:
                    dwl_hab=geo_data[geo_data["dwl_landmark_hab"]=="YES"]
                    dwl_hab=dwl_hab.drop_duplicates(subset="dwl_id")
                    display_metric(label="Total Dwelling", value=len(geo_data["dwl_id"].unique()), delta=len(dwl_hab), delta_label="habited", border_color="#f59e0b")
                    
                with col_metric[2]:
                    #Dwelling occupation rate
                    dwl_occupation_rate = len(dwl_hab) / len(geo_data["dwl_id"].unique()) * 100 if len(geo_data["dwl_id"].unique()) > 0 else 0
                    str_occupation_rate = len(str_hab) / len(geo_data["str_id"].unique()) * 100 if len(geo_data["str_id"].unique()) > 0 else 0

                    display_metric(label="Dwelling Occupation Rate", value=f"{dwl_occupation_rate:.2f}%", delta=f"{str_occupation_rate:.2f}%", delta_label="structure occupted", border_color="#10b981")

                
                
                col_table=st.columns([3,2])
                with col_table[0]:
                    #tableau des logement habité et non habités par région et département
                    habitable_table=geo_data.groupby(['dwl_region','dwl_landmark_hab'])['dwl_id'].nunique().reset_index()
                    habitable_table=habitable_table.pivot_table(index=['dwl_region'], columns='dwl_landmark_hab', values='dwl_id', fill_value=0).reset_index()
                    habitable_table["NO"]=habitable_table["NO"].astype(int)
                    habitable_table["YES"]=habitable_table["YES"].astype(int)
                    habitable_table.columns.name = None
                    habitable_table=habitable_table.rename(columns={"YES":"Dwelling habited", "NO":"Dwelling non Habited","dwl_region":"Region"})
                    make_cross_hist_b_ech(geo_data.drop_duplicates(subset="str_id"),var2="dwl_region",var1="str_landmark_hab",palette=["#158d29","#b11e14"],titre="Repartition of habited and non habited structure by region", height=350)
                with col_table[1]:
                    #create_pie_chart_from_df(geo_data,"str_type_build",cle="pie001")
                    infra_type_df=geo_data.groupby(by="str_type_infra").agg({"dwl_id":"size"}).reset_index()
                    infra_type_df["Frequence"]=round(100*infra_type_df["dwl_id"]/infra_type_df["dwl_id"].sum(),2)
                    infra_type_df["Frequence"]=infra_type_df["Frequence"].astype(str) + "%"
                    infra_type_df.columns=["Type of infrastructure","Number","Frequence"]
                    infra_type_df=infra_type_df.sort_values(by="Number",ascending=False)
                    
                    #st.write("Frequence of infrastructure type",unsafe_allow_html=True,)
                    display_dataframe(infra_type_df,header_color="#12a78e",text_color="#000000")
                    
                
                #outils de filtre
                col_f=st.columns([1,2,2])
                with col_f[0]:
                    #filtre sur les régions
                    region=st.selectbox("Choose region(s)",options=geo_data["dwl_region"].unique(),key="Reg001")
                    df_region=geo_data[geo_data['dwl_region']==region]
                with col_f[1]:
                    #filtre sur les départements
                    dep=st.multiselect("Choose dicstrict(s)", options=df_region["dwl_district"].unique(), default=df_region["dwl_district"].unique()[0],key="dep001")
                    df_dep=df_region[df_region['dwl_district'].isin(dep)]  if len(dep)>0 else df_region
                with col_f[2]:
                    #Filtre sur les ZD
                    df_dep["dwl_ea"]="ea"+ df_dep["dwl_ea"].astype(str) 
                    ea=st.multiselect("Choose ea", options=df_dep["dwl_ea"].unique(), default=df_dep["dwl_ea"].unique()[0:5]) 
                    df_ea=df_dep[df_dep["dwl_ea"].isin(ea)] if len(ea)>0 else df_dep
            
                cl_=st.columns([1,1])
                with cl_[0]:
                    sub_col=st.columns(2)
                    with sub_col[0]:
                        create_pie_chart_from_df(df_region,"dwl_landmark_hab",cle="pie002",title="Is dwelling habited?", colors=["#158d29","#b11e14"])
                    with sub_col[1]:
                        create_pie_chart_from_df(df_region,"str_type_build",cle="pie003",title="Type of build")
                    cross_df=pd.crosstab(df_ea["dwl_landmark_hab"],df_ea["dwl_ea"])
                    make_st_heatmap_echat2(cross_df,title="Habited and Non habited dwelling per enumeration area",height="200px", cle="heat002") 
                with cl_[1]:
                    #make_cross_hist_b_ech(df_region,var2="dwl_district",var1="dwl_landmark_hab",palette=["#158d29","#b11e14"])
                    make_cross_echart(df_region,var1="dwl_district", var2="dwl_landmark_hab",colors=["#b11e14","#158d29"], title="Repartition of habited and non habited dwelling by district",height="400px")
                    cross_df2=pd.crosstab(df_ea["str_landmark_hab"],df_ea["dwl_ea"])
                    make_st_heatmap_echat2(cross_df2,title="Habited and Non habited structure per enumeration area",height="200px", cle="heat003") 
                
                st.subheader("Carte")
                map_col=st.columns([1,4])
                with map_col[0]: #Map configuration
                    st.info("set map congafiguration")
                    aggregation=st.selectbox("Choose aggregation level", options=["Region","District"], key="map001")
                    contenu=st.selectbox("Choose content", options=["Dwelling","Structure"], key="map002")
                    selected_region=st.selectbox("Choose region", options=geo_data["dwl_region"].unique(),key="map003")
                    select_dep=st.selectbox("Choose district", options=geo_data[geo_data["dwl_region"]==selected_region]["dwl_district"].unique(),key="map004")
                    marquer=st.toggle("Add structure marquer",key="toggle001")
                    
                    data_marquer=geo_data[["str_id","dwl_latitude","dwl_longitude","str_landmark_hab","dwl_region","dwl_district"]]
                    data_marquer=data_marquer[data_marquer["dwl_district"]==select_dep]
                    
                    if aggregation=="Region":
                        agg_data=geo_data.groupby("dwl_region").agg({"str_id":"nunique","dwl_id":"nunique"}).reset_index()
                        agg_data=agg_data.rename(columns={"str_id":"Total_structure","dwl_id":"Total_dwelling"})
                        agg_data=agg_data.merge(df_shp_reg, right_on="NAME_1_2", left_on="dwl_region")
                        agg_data=agg_data.drop(columns=["NAME_1_2"])
                        
                    else:
                        agg_data=geo_data.groupby("dwl_district").agg({"str_id":"nunique","dwl_id":"nunique"}).reset_index()
                        agg_data=agg_data.rename(columns={"str_id":"Total_structure","dwl_id":"Total_dwelling"})
                        agg_data=agg_data.merge(df_shp, right_on="NAME_2", left_on="dwl_district")
                        agg_data=agg_data.drop(columns=["NAME_2"])
                with map_col[1]: # Mapping
                    agg_data = gpd.GeoDataFrame(agg_data,geometry="geometry",crs="EPSG:4326")
                    carte = mapping(
                            agg_data=agg_data,
                            data_marquer=data_marquer if marquer else None,
                            aggregation=aggregation,
                            contenu=contenu,
                            marquer=marquer,
                            selected_region=selected_region,
                            marker_var="str_landmark_hab"
                        )
                    # Afficher la carte dans Streamlit
                    st_folium(carte, width=600, height=780,returned_objects=[], key="map_display" )
            
            with tab_[1]:
                st.title("Indicateurs de progression")
                
            with tab_[2]:
                is_authenticated = authentication_system(required_status=["Utilisateur", "Administrateur"], key="supervisor_space")
                if is_authenticated:
                    user=st.session_state.username
                    st.write("Bienvenue dans votre espace superviseur, {} !".format(user))
                    dict_supervisor={"KENGNE":"ADAMAOUA",
                                     "MOMO":"OUEST",
                                     "TCHOUTO":"NORD",
                                     "ZUTCHI":"EST"}
                    
                    data_sup=geo_data[geo_data["dwl_region"]==dict_supervisor[user]]
                    col_metric=st.columns(3)
                    with col_metric[0]:
                        str_hab=data_sup[data_sup["str_landmark_hab"]=="YES"]
                        str_hab=str_hab.drop_duplicates(subset="str_id")
                        display_metric(label="Total Structure", value=len(data_sup["str_id"].unique()), delta=len(str_hab), delta_label="habited", border_color="#3b82f6")
                    
                    with col_metric[1]:
                        dwl_hab=data_sup[data_sup["dwl_landmark_hab"]=="YES"]
                        dwl_hab=dwl_hab.drop_duplicates(subset="dwl_id")
                        display_metric(label="Total Dwelling", value=len(data_sup["dwl_id"].unique()), delta=len(dwl_hab), delta_label="habited", border_color="#f59e0b")
                        
                    with col_metric[2]:
                        #Dwelling occupation rate
                        dwl_occupation_rate = len(dwl_hab) / len(data_sup["dwl_id"].unique()) * 100 if len(data_sup["dwl_id"].unique()) > 0 else 0
                        str_occupation_rate = len(str_hab) / len(data_sup["str_id"].unique()) * 100 if len(data_sup["str_id"].unique()) > 0 else 0

                        display_metric(label="Dwelling Occupation Rate", value=f"{dwl_occupation_rate:.2f}%", delta=f"{str_occupation_rate:.2f}%", delta_label="structure occupted", border_color="#10b981")

                    
                    
                    col_table=st.columns([3,2])
                    with col_table[0]:
                        #tableau des logement habité et non habités par région et département
                        habitable_table=data_sup.groupby(['dwl_region','dwl_landmark_hab'])['dwl_id'].nunique().reset_index()
                        habitable_table=habitable_table.pivot_table(index=['dwl_region'], columns='dwl_landmark_hab', values='dwl_id', fill_value=0).reset_index()
                        habitable_table["NO"]=habitable_table["NO"].astype(int)
                        habitable_table["YES"]=habitable_table["YES"].astype(int)
                        habitable_table.columns.name = None
                        habitable_table=habitable_table.rename(columns={"YES":"Dwelling habited", "NO":"Dwelling non Habited","dwl_region":"Region"})
                        make_cross_hist_b_ech(data_sup.drop_duplicates(subset="str_id"),var2="dwl_region",var1="str_landmark_hab",palette=["#158d29","#b11e14"],titre="Repartition of habited and non habited structure by region", height=350)
                    with col_table[1]:
                        #create_pie_chart_from_df(geo_data,"str_type_build",cle="pie001")
                        infra_type_df=data_sup.groupby(by="str_type_infra").agg({"dwl_id":"size"}).reset_index()
                        infra_type_df["Frequence"]=round(100*infra_type_df["dwl_id"]/infra_type_df["dwl_id"].sum(),2)
                        infra_type_df["Frequence"]=infra_type_df["Frequence"].astype(str) + "%"
                        infra_type_df.columns=["Type of infrastructure","Number","Frequence"]
                        infra_type_df=infra_type_df.sort_values(by="Number",ascending=False)
                        
                        #st.write("Frequence of infrastructure type",unsafe_allow_html=True,)
                        display_dataframe(infra_type_df,header_color="#12a78e",text_color="#000000")
                        
                    
                    #outils de filtre
                    col_f=st.columns([1,2,2])
                    with col_f[0]:
                        #filtre sur les régions
                        #region=st.selectbox("Choose region(s)",options=data_sup["dwl_region"].unique(),key="Reg001")
                        df_region=data_sup
                    with col_f[1]:
                        #filtre sur les départements
                        dep=st.multiselect("Choose dicstrict(s)", options=df_region["dwl_district"].unique(), default=df_region["dwl_district"].unique()[0],key="dep0010")
                        df_dep=df_region[df_region['dwl_district'].isin(dep)]  if len(dep)>0 else df_region
                    with col_f[2]:
                        #Filtre sur les ZD
                        df_dep["dwl_ea"]="ea"+ df_dep["dwl_ea"].astype(str) 
                        ea=st.multiselect("Choose ea", options=df_dep["dwl_ea"].unique(), default=df_dep["dwl_ea"].unique()[0:5], key="ea001") 
                        df_ea=df_dep[df_dep["dwl_ea"].isin(ea)] if len(ea)>0 else df_dep
                
                    cl_=st.columns([1,1])
                    with cl_[0]:
                        sub_col=st.columns(2)
                        with sub_col[0]:
                            create_pie_chart_from_df(df_region,"dwl_landmark_hab",cle="pie0020",title="Is dwelling habited?", colors=["#158d29","#b11e14"])
                        with sub_col[1]:
                            create_pie_chart_from_df(df_region,"str_type_build",cle="pie0030",title="Type of build")
                        cross_df=pd.crosstab(df_ea["dwl_landmark_hab"],df_ea["dwl_ea"])
                        make_st_heatmap_echat2(cross_df,title="Habited and Non habited dwelling per enumeration area",height="200px", cle="heat0020") 
                    with cl_[1]:
                        #make_cross_hist_b_ech(df_region,var2="dwl_district",var1="dwl_landmark_hab",palette=["#158d29","#b11e14"])
                        make_cross_echart(df_region,var1="dwl_district", var2="dwl_landmark_hab",colors=["#b11e14","#158d29"], title="Repartition of habited and non habited dwelling by district",height="400px", cle="cross0010")
                        cross_df2=pd.crosstab(df_ea["str_landmark_hab"],df_ea["dwl_ea"])
                        make_st_heatmap_echat2(cross_df2,title="Habited and Non habited structure per enumeration area",height="200px", cle="heat0030") 
                    
                    st.subheader("Carte")
                    map_col=st.columns([1,4])
                    with map_col[0]: #Map configuration
                        st.info("set map congafiguration")
                        aggregation=st.selectbox("Choose aggregation level", options=["Region","District"], key="map0010")
                        contenu=st.selectbox("Choose content", options=["Dwelling","Structure"], key="map0020")
                        selected_region=st.selectbox("Choose region", options=data_sup["dwl_region"].unique(),key="map0030")
                        select_dep=st.selectbox("Choose district", options=data_sup[data_sup["dwl_region"]==selected_region]["dwl_district"].unique(),key="map0040")
                        marquer=st.toggle("Add structure marquer",key="toggle0010")
                        
                        data_marquer=data_sup[["str_id","dwl_latitude","dwl_longitude","str_landmark_hab","dwl_region","dwl_district"]]
                        data_marquer=data_marquer[data_marquer["dwl_district"]==select_dep]
                        
                        if aggregation=="Region":
                            agg_data=data_sup.groupby("dwl_region").agg({"str_id":"nunique","dwl_id":"nunique"}).reset_index()
                            agg_data=agg_data.rename(columns={"str_id":"Total_structure","dwl_id":"Total_dwelling"})
                            agg_data=agg_data.merge(df_shp_reg, right_on="NAME_1_2", left_on="dwl_region")
                            agg_data=agg_data.drop(columns=["NAME_1_2"])
                            
                        else:
                            agg_data=data_sup.groupby("dwl_district").agg({"str_id":"nunique","dwl_id":"nunique"}).reset_index()
                            agg_data=agg_data.rename(columns={"str_id":"Total_structure","dwl_id":"Total_dwelling"})
                            agg_data=agg_data.merge(df_shp, right_on="NAME_2", left_on="dwl_district")
                            agg_data=agg_data.drop(columns=["NAME_2"])
                    with map_col[1]: # Mapping
                        agg_data = gpd.GeoDataFrame(agg_data,geometry="geometry",crs="EPSG:4326")
                        carte = mapping(
                                agg_data=agg_data,
                                data_marquer=data_marquer if marquer else None,
                                aggregation=aggregation,
                                contenu=contenu,
                                marquer=marquer,
                                selected_region=selected_region,
                                marker_var="str_landmark_hab"
                            )
                        # Afficher la carte dans Streamlit
                        st_folium(carte, width=600, height=780,returned_objects=[], key="map_display0" )
                
                        
            # Footer élégant
            st.markdown("---")
            st.markdown("""
                <div class='footer'>
                    <div style='display: flex; justify-content: center; align-items: center; gap: 20px; flex-wrap: wrap;'>
                        <div style='display: flex; align-items: center; gap: 8px;'>
                            <span style='font-size: 24px;'>📊</span>
                            <span style='font-weight: 600; color: #2c3e50;'>Dashboard Analytics</span>
                        </div>
                        <span style='color: #bdc3c7;'>|</span>
                        <div>
                            <span style='color: #7f8c8d;'>Créé avec</span>
                            <span style='color: #e74c3c; font-size: 16px;'>  </span>
                            <span style='color: #7f8c8d;'>Streamlit</span>
                        </div>
                        <span style='color: #bdc3c7;'>|</span>
                        <div style='color: #7f8c8d;'>
                            © 2025 Tableau de Bord
                        </div>
                    </div>
                    <div style='margin-top: 15px; padding-top: 15px; border-top: 1px solid rgba(0,0,0,0.1);'>
                        <div style='display: flex; justify-content: center; gap: 20px; font-size: 15px; color: #95a5a6;'>
                            <span>📧 landrykengne99@gmail.com</span>
                            <span>📱 +237 6 98 28 05 37</span>
                            <span>🌐 www.dashboard-analytics.fr</span>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
        main()