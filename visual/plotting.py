# visual/plotting.py
import folium
import matplotlib.pyplot as plt

def create_folium_map(locations, path_indices=None):
    m = folium.Map(location=[37.7648, 30.5566], zoom_start=11)
    for i, loc in enumerate(locations):
        color = 'red' if i == 0 else 'green'
        icon = 'plus-sign' if i == 0 else 'user'
        folium.Marker(
            [loc['lat'], loc['lon']], popup=loc['name'], tooltip=loc['name'],
            icon=folium.Icon(color=color, icon=icon)
        ).add_to(m)
    
    if path_indices:
        route_coords = [[locations[i]['lat'], locations[i]['lon']] for i in path_indices]
        folium.PolyLine(route_coords, color="blue", weight=4, opacity=0.7).add_to(m)
    return m

def plot_convergence(history):
    fig, ax = plt.subplots()
    ax.plot(history)
    ax.set_title("Optimizasyon Grafiği")
    ax.set_ylabel("Mesafe (m)")
    ax.set_xlabel("İterasyon")
    return fig