import streamlit as st
import googlemaps
import numpy as np
import os
from dotenv import load_dotenv # Eksik olan import eklendi
load_dotenv()
API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

def get_google_distance_matrix(locations, gmaps_client):
    """
    Google Maps Limitini (Max 100 elements) aşmamak için
    verileri satır satır çeker. 16x16 = 256 eleman olduğu için bu yöntem şart.
    """
    coords = [(loc["lat"], loc["lon"]) for loc in locations]
    size = len(coords)
    matrix = np.zeros((size, size))

    # İlerleme çubuğu ekleyelim çünkü 16 sorgu sürebilir
    progress_bar = st.progress(0)
    status_text = st.empty()

    try:
        for i in range(size):
            # Kullanıcıya bilgi ver
            status_text.text(f"Google Maps Verileri Çekiliyor: {i+1}/{size} tamamlandı...")
            progress_bar.progress((i + 1) / size)

            origin = [coords[i]] 
            destinations = coords 
            
            # API Çağrısı (Her seferde 1x16 = 16 eleman çeker, limit aşılmaz)
            result = gmaps_client.distance_matrix(origin, destinations, mode="driving")
            
            if 'rows' in result and len(result['rows']) > 0:
                elements = result['rows'][0]['elements']
                for j, element in enumerate(elements):
                    if element['status'] == 'OK':
                        matrix[i][j] = element['distance']['value']
                    else:
                        matrix[i][j] = 999999 
            else:
                 st.warning(f"{locations[i]['name']} verisi alınamadı.")
        
        status_text.text("Veri çekme tamamlandı!")
        progress_bar.empty() # Çubuğu temizle
        return matrix
    except Exception as e:
        st.error(f"API Hatası: {e}")
        return None
