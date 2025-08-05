import pandas as pd
import folium
import folium.plugins as plugins
import io
from PIL import Image


# Charger les données depuis un fichier CSV
file_path = 'extract.csv'  # Remplacez par le chemin de votre fichier CSV
data = pd.read_csv(file_path)

# Créer une carte centrée sur la France
france_map = folium.Map(location=[46.603354, 1.888334], tiles="Cartodb dark_matter", zoom_start=6)


# Définir une fonction pour déterminer la couleur en fonction du type
def get_color(type_lieu):
    color_map = {
        'inbs_civ': 'green',
        'cnpe': 'orange',
        'mil': 'red',
        'dam': 'purple',
        'dga': 'pink',
        'order': 'blue',
        'command': 'lightgreen',
        'weapons': 'darkred'
    }
    return color_map.get(type_lieu, 'gray')  # 'gray' est la couleur par défaut si le type n'est pas reconnu


# Définir une fonction pour obtenir l'icône en fonction du type
def get_icon(type_lieu):
    icon_map = {
        'inbs_civ': 'cogs',
        'cnpe': 'bolt',
        'mil': 'plane',
        'dam': 'cogs',
        'dga': 'cogs',
        'order': 'tower-cell',
        'command': 'chess-rook',
        'weapons': 'radiation'
    }
    return icon_map.get(type_lieu, 'question')  # 'question' est l'icône par défaut si le type n'est pas reconnu


# Ajouter des marqueurs pour chaque lieu
for index, row in data.iterrows():
    folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=row['name'],
        icon=plugins.BeautifyIcon(
            text_color=get_color(row['type']),
            border_color=get_color(row['type']),
            background_color='white',
            icon=get_icon(row['type']),
            icon_shape='circle',
            prefix='fa')
    ).add_to(france_map)

# Marqueurs utilisés comme légende
folium.Marker(
    location=[48, -26],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('inbs_civ'), text_color=get_color('inbs_civ'), border_color=get_color('inbs_civ'))
).add_to(france_map)
folium.Marker(
    location=[47.5, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('cnpe'), text_color=get_color('cnpe'), border_color=get_color('cnpe'))
).add_to(france_map)
folium.Marker(
    location=[47, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('mil'), text_color=get_color('mil'), border_color=get_color('mil'))
).add_to(france_map)
folium.Marker(
    location=[46.5, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('dam'), text_color=get_color('dam'), border_color=get_color('dam'))
).add_to(france_map)
folium.Marker(
    location=[46, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('dga'), text_color=get_color('dga'), border_color=get_color('dga'))
).add_to(france_map)
folium.Marker(
    location=[45.5, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('order'), text_color=get_color('order'), border_color=get_color('order'))
).add_to(france_map)
folium.Marker(
    location=[45.0, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('command'), text_color=get_color('command'), border_color=get_color('command'))
).add_to(france_map)
folium.Marker(
    location=[44.5, -6],
    icon=plugins.BeautifyIcon(prefix='fa', icon_shape='circle', background_color='white', icon=get_icon('weapons'), text_color=get_color('weapons'), border_color=get_color('weapons'))
).add_to(france_map)

# Sauvegarder la carte dans un fichier HTML
map_file_path = 'france_map.html'
france_map.save(map_file_path)
print("Carte générée et sauvegardée sous france_map.html")
