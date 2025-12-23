import streamlit as st
import googlemaps
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_folium import st_folium
import folium
from data.coordinates import locations
from core.matrix_utils import get_google_distance_matrix
from core.ant_algorithm import AntColonyOptimization
from visual.plotting import create_folium_map, plot_convergence

# --- AYARLAR VE SAYFA DÜZENİ ---
st.set_page_config(page_title="Isparta Aşı Rotası Optimizasyonu", layout="wide")

st.title("🚑 Isparta Sağlık Müdürlüğü - Gezici Aşı Ekibi Rota Optimizasyonu")
st.markdown("""
**Senaryo 0:** Sağlık Bakanlığı ekibinin, Isparta il merkezinden çıkarak kırsaldaki **15 farklı köyde** çocuklara aşı yapıp tekrar merkeze dönmesi için en kısa rotanın belirlenmesi.
""")


# --- SIDEBAR (PARAMETRELER) ---
st.sidebar.header("⚙️ Rota Ayarları")

col1, col2 = st.sidebar.columns(2)
with col1:
    ant_count = st.number_input("Karınca Sayısı", min_value=1, value=30) # Nokta çok olduğu için karınca arttı
    iterations = st.number_input("İterasyon Sayısı", min_value=1, value=60)
    alpha = st.slider("Alpha (Feromon)", 0.1, 5.0, 1.0)

with col2:
    beta = st.slider("Beta (Mesafe)", 0.1, 5.0, 2.0)
    evaporation_rate = st.slider("Buharlaşma", 0.0, 1.0, 0.5)

# API Anahtarı Yönetimi
api_key = None
try:
    api_key = st.secrets["general"]["GOOGLE_MAPS_API_KEY"]
    gmaps = googlemaps.Client(key=api_key)
    api_status = "✅ API Anahtarı Hazır"
except:
    api_status = "❌ API Anahtarı Yok"
    st.error("Lütfen .streamlit/secrets.toml dosyasını kontrol edin.")

st.sidebar.markdown(f"**Durum:** {api_status}")

# --- 2. FONKSİYONLAR ---



# --- ACO ALGORİTMASI ---

# --- 3. UYGULAMA MANTIĞI ---

# Session State (Hafıza)
if 'calculation_done' not in st.session_state:
    st.session_state.calculation_done = False
    st.session_state.best_path = None
    st.session_state.history = None
    st.session_state.total_km = 0

if st.button("🚑 Aşı Rotasını Hesapla"):
    if api_key:
        # Veri çekme fonksiyonu kendi içinde spinner/progress bar barındırıyor
        distance_matrix = get_google_distance_matrix(locations, gmaps)
        
        if distance_matrix is not None:
            with st.spinner('Karıncalar en kısa köy rotasını hesaplıyor...'):
                # ACO Başlat
                aco = AntColonyOptimization(
                    distances=distance_matrix, 
                    n_ants=ant_count, 
                    n_best=int(ant_count/2), 
                    n_iterations=iterations, 
                    decay=evaporation_rate, 
                    alpha=alpha, 
                    beta=beta
                )
                
                best_path, history = aco.run()
                
                st.session_state.calculation_done = True
                st.session_state.best_path = best_path
                st.session_state.history = history
                st.session_state.total_km = best_path[1] / 1000.0
                
                st.success("Rota Planlandı!")
    else:
        st.error("API Anahtarı eksik!")

# Sonuçları Göster
if st.session_state.calculation_done:
    path_indices = st.session_state.best_path[0]
    total_km = st.session_state.total_km
    history = st.session_state.history
    
    col_res1, col_res2 = st.columns([1, 2])
    
    with col_res1:
        st.info(f"**Toplam Yol:** {total_km:.2f} km")
        st.markdown("### 📋 Köy Ziyaret Sırası")
        for i, idx in enumerate(path_indices):
            icon = "🏥" if i==0 or i==len(path_indices)-1 else "💉"
            st.write(f"{i+1}. {icon} {locations[idx]['name']}")
        
        fig, ax = plt.subplots()
        ax.plot(history)
        ax.set_title("Optimizasyon Grafiği")
        ax.set_ylabel("Mesafe (m)")
        ax.set_xlabel("İterasyon")
        st.pyplot(fig)
        

    with col_res2:
        m = folium.Map(location=[37.7648, 30.5566], zoom_start=11)
        
        for i, loc in enumerate(locations):
            color = 'red' if i == 0 else 'green' # Merkez kırmızı, köyler yeşil
            icon = 'plus-sign' if i == 0 else 'user'
            folium.Marker(
                [loc['lat'], loc['lon']], 
                popup=loc['name'], 
                tooltip=loc['name'],
                icon=folium.Icon(color=color, icon=icon)
            ).add_to(m)
        
        route_coords = [[locations[i]['lat'], locations[i]['lon']] for i in path_indices]
        folium.PolyLine(route_coords, color="blue", weight=4, opacity=0.7).add_to(m)
        
        st_folium(m, width=900, height=600)

if not st.session_state.calculation_done:
    st.info("Isparta'daki aşı yapılacak köyleri görmek için butona basın.")
    m_start = folium.Map(location=[37.7648, 30.5566], zoom_start=11)
    for loc in locations:
        folium.Marker([loc['lat'], loc['lon']], popup=loc['name']).add_to(m_start)
    st_folium(m_start, width=800, height=400)