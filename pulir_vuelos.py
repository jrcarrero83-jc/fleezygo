with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Corregir la URL exacta de búsqueda de vuelos en Kiwi.com
html = html.replace(
    "var u = 'https://kiwi.com' + encodeURIComponent(o)",
    "var u = 'https://kiwi.com' + encodeURIComponent(o)"
)

# 2. Agregar atributos bilingües (EN/ES) a pestañas, selectores y botón de vuelos
reemplazos = [
    ('id="tabBtnStays" onclick="switchSearchTab(\'stays\')">🏨 Stays</button>',
     'id="tabBtnStays" onclick="switchSearchTab(\'stays\')" data-en="🏨 Stays" data-es="🏨 Alojamientos">🏨 Stays</button>'),
    ('id="tabBtnFlights" onclick="switchSearchTab(\'flights\')">✈️ Flights</button>',
     'id="tabBtnFlights" onclick="switchSearchTab(\'flights\')" data-en="✈️ Flights" data-es="✈️ Vuelos">✈️ Flights</button>'),
    ('<option value="1">1 Adult</option>', '<option value="1" data-en="1 Adult" data-es="1 Adulto">1 Adult</option>'),
    ('<option value="2">2 Adults</option>', '<option value="2" data-en="2 Adults" data-es="2 Adultos">2 Adults</option>'),
    ('<option value="3">3 Adults</option>', '<option value="3" data-en="3 Adults" data-es="3 Adultos">3 Adults</option>'),
    ('<option value="4">4+ Adults</option>', '<option value="4" data-en="4+ Adults" data-es="4+ Adultos">4+ Adults</option>'),
    ('<button type="submit" class="live-search-btn">Search Flights</button>',
     '<button type="submit" class="live-search-btn" data-en="Search Flights" data-es="Buscar Vuelos">Search Flights</button>')
]

for viejo, nuevo in reemplazos:
    html = html.replace(viejo, nuevo)

# 3. Asegurar que toggleLanguage() también actualice los placeholders (From/To -> Origen/Destino)
if "data-placeholder-en" not in html.split("function toggleLanguage()")[1]:
    html = html.replace(
        "var searchInput = document.getElementById('globalDest');",
        "document.querySelectorAll('[data-placeholder-en]').forEach(function(inp){ inp.placeholder = inp.getAttribute('data-placeholder-' + currentLang); });\n            var searchInput = document.getElementById('globalDest');"
    )

# 4. Añadir enlace "Flights" en el menú superior si no existe
if 'onclick="switchSearchTab(\'flights\')"' not in html.split("</header>")[0]:
    html = html.replace(
        '<a href="#featured" data-en="Explore Stays" data-es="Explorar Estancias">Explore Stays</a>',
        '<a href="#featured" onclick="switchSearchTab(\'stays\')" data-en="Explore Stays" data-es="Explorar Estancias">Explore Stays</a>\n                <a href="#staysSearchForm" onclick="switchSearchTab(\'flights\')" data-en="Flights" data-es="Vuelos">Flights</a>'
    )

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("PULIDO_COMPLETADO")