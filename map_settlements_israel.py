import folium

# Approximate coordinates for the locations
locations = {
    "שפרעם": (32.805, 35.171),
    "עראבה": (32.853, 35.336),
    "אבו סנאן": (32.961, 35.169),
    "סחנין": (32.862, 35.304),
    "איכסאל": (32.708, 35.323),
    "שיבלי-אום אל-גנם": (32.692, 35.400),
    "זרזיר": (32.724, 35.220),
    "ביר אל-מכסור": (32.781, 35.237),
    "בסמת טבעון": (32.740, 35.200),
    "כעביה-טבאש-חג'اج'רה": (32.727, 35.193),
    "רמלה": (31.931, 34.873),
    "ג'לג'וליה": (32.152, 34.954),
    "קלנסווה": (32.284, 34.981),
    "טובא-זנגריה": (33.002, 35.576),
    "מע'אר": (32.889, 35.407),
    "פקיעין": (32.978, 35.333),
    "ראמה": (32.938, 35.370),
    "ג'ת": (32.400, 35.040),
    "ג'סר א-זרקא": (32.533, 34.908),
    "אום אל-פחם": (32.517, 35.152),
}

# Create map centered in northern Israel
m = folium.Map(location=[32.7, 35.1], zoom_start=8)

# Add markers
for name, coords in locations.items():
    folium.Marker(location=coords, popup=name).add_to(m)

# Save map
file_path = "/mnt/data/map_settlements_israel.html"
m.save(file_path)

file_path