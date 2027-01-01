import json

# ==============================================================================
# 1. PEGA AQUÍ TU SCRIPT DE TRAVELPAYOUTS DRIVE (entre las triples comillas)
# ==============================================================================
TRAVELPAYOUTS_SCRIPT = """
    <script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2">
      (function () {
          var script = document.createElement("script");
          script.async = 1;
          script.setAttribute("data-cmp-ab","2");
          script.src = 'https://emrldco.com/NjI5Njc3.js?t=629677';
          document.head.appendChild(script);
      })();
    </script>
    <script>
      (function (s, t, a, y, twenty, two) {
        s.Stay22 = s.Stay22 || {};
        s.Stay22.params = { lmaID: '6b36f9dcd66174e7aae1f0f6' };
        twenty = t.createElement(a);
        two = t.getElementsByTagName(a)[0];
        twenty.async = 1;
        twenty.src = y;
        two.parentNode.insertBefore(twenty, two);
      })(window, document, 'script', 'https://lma.stay22.com/letmeallez.js');
    </script>
"""

# ==============================================================================
# 2. BASE DE DATOS DE ALOJAMIENTOS TOP MUNDIALES (Fácil de ampliar)
# ==============================================================================
STAYS = [
    {
        "region": "americas",
        "tag_en": "Surf & Ocean Views", "tag_es": "Surf y Vista al Mar",
        "price": 32,
        "loc_en": "San Juan del Sur, Nicaragua", "loc_es": "San Juan del Sur, Nicaragua",
        "name": "Hola Ola Hostel",
        "img": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Ocean view pool & hammocks", "Free shuttle to town & beaches", "Fast WiFi & social dinners"],
        "perks_es": ["Piscina con vista al mar y hamacas", "Transporte gratis al pueblo y playas", "WiFi rápido y cenas sociales"],
        "query": "Hola+Ola+Hostel+San+Juan+del+Sur"
    },
    {
        "region": "americas",
        "tag_en": "Volcano Views", "tag_es": "Vistas a Volcanes",
        "price": 35,
        "loc_en": "Antigua, Guatemala", "loc_es": "Antigua, Guatemala",
        "name": "Maya Papaya Hostel",
        "img": "https://images.unsplash.com/photo-1518780664697-55e3ad937233?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Lush garden courtyard & bar", "Gourmet breakfast included", "Steps from Central Park"],
        "perks_es": ["Patio con jardín exuberante y bar", "Desayuno gourmet incluido", "A pasos del Parque Central"],
        "query": "Maya+Papaya+Antigua+Guatemala"
    },
    {
        "region": "americas",
        "tag_en": "Caribbean Island", "tag_es": "Isla Caribeña",
        "price": 44,
        "loc_en": "Bocas del Toro, Panama", "loc_es": "Bocas del Toro, Panamá",
        "name": "Selina Bocas del Toro",
        "img": "https://images.unsplash.com/photo-1540541338287-41700207dee6?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Overwater deck & ocean access", "Coworking space & yoga classes", "Heart of Isla Colón"],
        "perks_es": ["Terraza sobre el mar y acceso al agua", "Espacio coworking y clases de yoga", "En el corazón de Isla Colón"],
        "query": "Selina+Bocas+del+Toro"
    },
    {
        "region": "europe",
        "tag_en": "Best Value Hostel", "tag_es": "Mejor Calidad-Precio",
        "price": 38,
        "loc_en": "Madrid, Spain", "loc_es": "Madrid, España",
        "name": "The Hat Madrid",
        "img": "https://images.unsplash.com/photo-1555854877-bab0e564b8d5?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Rooftop bar & social vibe", "2 mins walk from Plaza Mayor", "High-speed fiber WiFi"],
        "perks_es": ["Terraza en azotea y buen ambiente", "A 2 min caminando de Plaza Mayor", "WiFi de fibra óptica rápido"],
        "query": "The+Hat+Madrid"
    },
    {
        "region": "americas",
        "tag_en": "Digital Nomad Pick", "tag_es": "Favorito Nómada Digital",
        "price": 52,
        "loc_en": "Medellín, Colombia", "loc_es": "Medellín, Colombia",
        "name": "Los Patios Hostel Boutique",
        "img": "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Dedicated coworking spaces", "Rooftop pool & gym in El Poblado", "Private suites & luxury dorms"],
        "perks_es": ["Espacios dedicados de coworking", "Piscina en azotea y gimnasio en El Poblado", "Suites privadas y habitaciones compartidas"],
        "query": "Los+Patios+Hostel+Medellin"
    },
    {
        "region": "europe",
        "tag_en": "Boutique Comfort", "tag_es": "Confort Boutique",
        "price": 65,
        "loc_en": "Lisbon, Portugal", "loc_es": "Lisboa, Portugal",
        "name": "Selina Secret Garden Lisbon",
        "img": "https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Quiet garden & outdoor pool", "Ergonomic desks & fast internet", "Heart of Cais do Sodré"],
        "perks_es": ["Jardín tranquilo y piscina exterior", "Escritorios ergonómicos e internet rápido", "En el corazón de Cais do Sodré"],
        "query": "Selina+Secret+Garden+Lisbon"
    },
    {
        "region": "americas",
        "tag_en": "Beach & Relax", "tag_es": "Playa y Descanso",
        "price": 48,
        "loc_en": "Tulum, Mexico", "loc_es": "Tulum, México",
        "name": "Mayan Monkey Tulum",
        "img": "https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Tropical pool & chill lounge", "Coworking area with AC", "10 mins bike ride to the beach"],
        "perks_es": ["Piscina tropical y zona lounge", "Área de coworking con aire acondicionado", "A 10 min en bicicleta de la playa"],
        "query": "Mayan+Monkey+Tulum"
    },
    {
        "region": "asia",
        "tag_en": "Tropical Paradise", "tag_es": "Paraíso Tropical",
        "price": 42,
        "loc_en": "Canggu, Bali, Indonesia", "loc_es": "Canggu, Bali, Indonesia",
        "name": "Kos One Hostel",
        "img": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Resort-style lagoon pool", "Rice field sunset views", "Walkable to top cafes & surf"],
        "perks_es": ["Piscina estilo resort", "Vistas al atardecer en los arrozales", "Cerca de los mejores cafés y surf"],
        "query": "Kos+One+Hostel+Canggu"
    },
    {
        "region": "europe",
        "tag_en": "Design & Location", "tag_es": "Diseño y Ubicación",
        "price": 58,
        "loc_en": "Barcelona, Spain", "loc_es": "Barcelona, España",
        "name": "Generator Barcelona",
        "img": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Located in trendy Gràcia district", "Private rooms & stylish lounges", "24/7 reception & fast WiFi"],
        "perks_es": ["Ubicado en el barrio de Gràcia", "Habitaciones privadas y salones modernos", "Recepción 24/7 y WiFi rápido"],
        "query": "Generator+Barcelona"
    },
    {
        "region": "americas",
        "tag_en": "Urban Escape", "tag_es": "Escapada Urbana",
        "price": 45,
        "loc_en": "Mexico City, Mexico", "loc_es": "Ciudad de México, México",
        "name": "Casa Pepe Boutique Hostel",
        "img": "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Historic Center steps from Zócalo", "Rooftop taco bar & live music", "Breakfast included & comfy beds"],
        "perks_es": ["Centro Histórico a pasos del Zócalo", "Terraza con tacos y música en vivo", "Desayuno incluido y camas cómodas"],
        "query": "Casa+Pepe+Mexico+City"
    },
    {
        "region": "asia",
        "tag_en": "Modern Comfort", "tag_es": "Confort Moderno",
        "price": 34,
        "loc_en": "Bangkok, Thailand", "loc_es": "Bangkok, Tailandia",
        "name": "Bed Station Hostel Khaosan",
        "img": "https://images.unsplash.com/photo-1563911302283-d2bc129e7570?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Outdoor pool & sun deck", "Industrial luxury design", "Quiet sleep pods & strong AC"],
        "perks_es": ["Piscina exterior y solárium", "Diseño industrial de lujo", "Cápsulas silenciosas y aire acondicionado"],
        "query": "Bed+Station+Hostel+Khaosan+Bangkok"
    },
    {
        "region": "europe",
        "tag_en": "Historic Charm", "tag_es": "Encanto Histórico",
        "price": 62,
        "loc_en": "Rome, Italy", "loc_es": "Roma, Italia",
        "name": "The RomeHello",
        "img": "https://images.unsplash.com/photo-1529290130-4ca3753253ae?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["10 mins walk to Trevi Fountain", "Garden courtyard & table tennis", "Spacious private & shared rooms"],
        "perks_es": ["A 10 min caminando de la Fontana di Trevi", "Patio ajardinado y zonas de ocio", "Habitaciones amplias privadas y compartidas"],
        "query": "The+RomeHello+Rome"
    },
    {
        "region": "americas",
        "tag_en": "Surf & Nature", "tag_es": "Surf y Naturaleza",
        "price": 55,
        "loc_en": "Santa Teresa, Costa Rica", "loc_es": "Santa Teresa, Costa Rica",
        "name": "Selina Santa Teresa North",
        "img": "https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Steps from world-class surf beach", "Jungle coworking & yoga deck", "Pool & wellness restaurant"],
        "perks_es": ["A pasos de playa de surf de clase mundial", "Coworking en la selva y terraza de yoga", "Piscina y restaurante saludable"],
        "query": "Selina+Santa+Teresa+North"
    },
    {
        "region": "europe",
        "tag_en": "Canal Views", "tag_es": "Vistas al Canal",
        "price": 75,
        "loc_en": "Amsterdam, Netherlands", "loc_es": "Ámsterdam, Países Bajos",
        "name": "ClinkNOORD Hostel",
        "img": "https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["Free 3-min ferry to Central Station", "1920s laboratory turned design hotel", "Live music & quiet study areas"],
        "perks_es": ["Ferry gratis de 3 min a Estación Central", "Edificio histórico renovado de diseño", "Música en vivo y zonas tranquilas"],
        "query": "ClinkNOORD+Amsterdam"
    },
    {
        "region": "asia",
        "tag_en": "Smart Pods", "tag_es": "Cápsulas Inteligentes",
        "price": 46,
        "loc_en": "Tokyo, Japan", "loc_es": "Tokio, Japón",
        "name": "The Millennials Shibuya",
        "img": "https://images.unsplash.com/photo-1503899036084-c55cdd92da26?auto=format&fit=crop&w=800&q=80",
        "perks_en": ["High-tech reclining smart beds", "Heart of Shibuya Crossing", "Free evening beer & coworking lounge"],
        "perks_es": ["Camas inteligentes reclinables", "En el corazón de Shibuya", "Cerveza gratis por la tarde y coworking"],
        "query": "The+Millennials+Shibuya+Tokyo"
    }
]

# ==============================================================================
# 3. GENERACIÓN DE TARJETAS Y ARCHIVO INDEX.HTML
# ==============================================================================
cards_html = ""
for s in STAYS:
    cards_html += f"""
            <article class="card" data-region="{s['region']}">
                <div class="card-img" style="background-image: url('{s['img']}');">
                    <span class="tag" data-en="{s['tag_en']}" data-es="{s['tag_es']}">{s['tag_en']}</span>
                    <span class="price-badge" data-en="From ${s['price']}/night" data-es="Desde ${s['price']}/noche">From ${s['price']}/night</span>
                </div>
                <div class="card-body">
                    <div>
                        <div class="location" data-en="{s['loc_en']}" data-es="{s['loc_es']}">{s['loc_en']}</div>
                        <h3>{s['name']}</h3>
                        <ul class="perks">
                            <li data-en="• {s['perks_en'][0]}" data-es="• {s['perks_es'][0]}">• {s['perks_en'][0]}</li>
                            <li data-en="• {s['perks_en'][1]}" data-es="• {s['perks_es'][1]}">• {s['perks_en'][1]}</li>
                            <li data-en="• {s['perks_en'][2]}" data-es="• {s['perks_es'][2]}">• {s['perks_en'][2]}</li>
                        </ul>
                    </div>
                    <a href="https://www.booking.com/searchresults.html?ss={s['query']}" target="_blank" rel="nofollow noopener" class="btn" data-en="Check Availability & Deals →" data-es="Ver Disponibilidad y Ofertas →">Check Availability & Deals →</a>
                </div>
            </article>
"""

html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta name="google-site-verification" content="zI6g3WgUDETQVyQc8SlVA_X4EbemyAOso5xOk8ZuDCs" />
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FleezyGo | Handpicked Stays, Hostels & Hotels Worldwide</title>
    <meta name="description" content="Escape easy, sleep better. Discover curated hostels, boutique hotels, and work-friendly stays across Europe, the Americas, and Asia.">
    <meta name="author" content="Junior Carrero - Founder & CEO, FleezyGo">
    {TRAVELPAYOUTS_SCRIPT}
    <style>
        :root {{
            --primary: #0f172a;
            --accent: #f97316;
            --accent-hover: #ea580c;
            --bg: #f8fafc;
            --card-bg: #ffffff;
            --text: #334155;
            --muted: #64748b;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
        body {{ background-color: var(--bg); color: var(--text); line-height: 1.6; }}
        
        header {{ background: var(--primary); color: #fff; padding: 1.1rem 5%; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 100; box-shadow: 0 2px 10px rgba(0,0,0,0.15); }}
        .logo {{ font-size: 1.65rem; font-weight: 800; letter-spacing: -0.5px; color: #fff; text-decoration: none; }}
        .logo span {{ color: var(--accent); }}
        .nav-group {{ display: flex; align-items: center; gap: 1.2rem; }}
        nav a {{ color: #cbd5e1; text-decoration: none; font-size: 0.95rem; font-weight: 500; transition: color 0.2s; }}
        nav a:hover {{ color: #fff; }}
        .lang-btn {{ background: rgba(255,255,255,0.12); color: #fff; border: 1px solid rgba(255,255,255,0.25); padding: 0.4rem 0.85rem; border-radius: 6px; cursor: pointer; font-weight: 700; font-size: 0.85rem; transition: all 0.2s; }}
        .lang-btn:hover {{ background: var(--accent); border-color: var(--accent); }}

        .hero {{ background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); color: #fff; text-align: center; padding: 4.5rem 5% 4rem; }}
        .hero h1 {{ font-size: 2.8rem; max-width: 780px; margin: 0 auto 1rem; line-height: 1.15; font-weight: 800; }}
        .hero p {{ font-size: 1.15rem; color: #cbd5e1; max-width: 620px; margin: 0 auto 1.8rem; }}
        .badge-bar {{ display: flex; justify-content: center; gap: 0.8rem; flex-wrap: wrap; font-size: 0.85rem; color: #94a3b8; }}
        .badge-bar span {{ background: rgba(255,255,255,0.08); padding: 0.4rem 0.9rem; border-radius: 20px; }}

                .live-search-bar {{ background: #ffffff; padding: 0.7rem; border-radius: 14px; max-width: 860px; margin: 2rem auto 0; display: grid; grid-template-columns: 2fr 1.2fr 1.2fr 0.9fr 1.2fr; gap: 0.6rem; box-shadow: 0 12px 30px rgba(0,0,0,0.3); }}
        .live-search-bar input, .live-search-bar select {{ width: 100%; padding: 0.85rem 0.9rem; border: 1px solid #e2e8f0; border-radius: 9px; font-size: 0.95rem; color: var(--primary); outline: none; background: #f8fafc; }}
        .live-search-btn {{ background: var(--accent); color: #fff; border: none; border-radius: 9px; font-weight: 800; font-size: 1rem; cursor: pointer; padding: 0.85rem 1.2rem; }}
        @media (max-width: 820px) {{ .live-search-bar {{ grid-template-columns: 1fr; }} }}

        .container {{ max-width: 1180px; margin: 3rem auto; padding: 0 5%; }}
        .top-bar {{ display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: 1rem; margin-bottom: 2rem; }}
        .section-title {{ font-size: 1.85rem; color: var(--primary); margin-bottom: 0.3rem; }}
        .section-sub {{ color: var(--muted); }}

        .filter-tabs {{ display: flex; gap: 0.5rem; flex-wrap: wrap; }}
        .filter-btn {{ background: #e2e8f0; color: var(--primary); border: none; padding: 0.55rem 1.1rem; border-radius: 8px; font-weight: 700; font-size: 0.9rem; cursor: pointer; transition: all 0.2s; }}
        .filter-btn.active, .filter-btn:hover {{ background: var(--primary); color: #fff; }}

        .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1.8rem; }}
        .card {{ background: var(--card-bg); border-radius: 14px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.06); transition: transform 0.2s, box-shadow 0.2s; display: flex; flex-direction: column; }}
        .card:hover {{ transform: translateY(-5px); box-shadow: 0 12px 25px rgba(0,0,0,0.1); }}
        .card-img {{ height: 210px; background-size: cover; background-position: center; position: relative; background-color: #cbd5e1; }}
        .tag {{ position: absolute; top: 12px; left: 12px; background: var(--primary); color: #fff; font-size: 0.72rem; font-weight: 700; padding: 0.3rem 0.7rem; border-radius: 6px; text-transform: uppercase; letter-spacing: 0.5px; }}
        .price-badge {{ position: absolute; bottom: 12px; right: 12px; background: #fff; color: var(--primary); font-weight: 800; padding: 0.35rem 0.85rem; border-radius: 8px; font-size: 0.95rem; box-shadow: 0 2px 8px rgba(0,0,0,0.18); }}

        .card-body {{ padding: 1.5rem; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; }}
        .location {{ font-size: 0.82rem; color: var(--accent); font-weight: 700; text-transform: uppercase; margin-bottom: 0.3rem; letter-spacing: 0.5px; }}
        .card h3 {{ font-size: 1.25rem; color: var(--primary); margin-bottom: 0.7rem; }}
        .perks {{ list-style: none; margin-bottom: 1.5rem; font-size: 0.9rem; color: var(--muted); }}
        .perks li {{ margin-bottom: 0.35rem; }}

        .btn {{ display: block; text-align: center; background: var(--accent); color: #fff; text-decoration: none; padding: 0.9rem; border-radius: 8px; font-weight: 700; transition: background 0.2s; }}
        .btn:hover {{ background: var(--accent-hover); }}
        .no-results {{ text-align: center; padding: 3rem; color: var(--muted); display: none; font-size: 1.1rem; grid-column: 1 / -1; }}

        footer {{ background: var(--primary); color: #94a3b8; text-align: center; padding: 3rem 5%; margin-top: 5rem; font-size: 0.9rem; }}
        footer p {{ max-width: 720px; margin: 0.5rem auto; }}
        @media (max-width: 600px) {{ .hero h1 {{ font-size: 2.1rem; }} }}
            #globalDest { flex: 2.5 !important; min-width: 260px !important; }
        #guests { min-width: 145px !important; }
        .live-search-bar { max-width: 1020px !important; }
    </style>
</head>
<body>

    <header>
        <a href="/" class="logo">Fleezy<span>Go</span></a>
        <div class="nav-group">
            <nav>
                <a href="#featured" data-en="Explore Stays" data-es="Explorar Estancias">Explore Stays</a>
            </nav>
            <button class="lang-btn" id="langToggle" onclick="toggleLanguage()">🌐 ES</button>
        </div>
    </header>

    <section class="hero">
        <h1 data-en="Escape Easy. Sleep Better." data-es="Escapa Fácil. Duerme Mejor.">Escape Easy. Sleep Better.</h1>
        <p data-en="Handpicked hostels, boutique hotels, and work-friendly stays across Europe, the Americas, and Asia."
           data-es="Hostales seleccionados, hoteles boutique y alojamientos ideales para trabajar en Europa, América y Asia.">
           Handpicked hostels, boutique hotels, and work-friendly stays across Europe, the Americas, and Asia.
        </p>
        <div class="badge-bar">
            <span data-en="✓ Verified Fast WiFi" data-es="✓ WiFi Rápido Verificado">✓ Verified Fast WiFi</span>
            <span data-en="✓ Best Price Deals" data-es="✓ Mejores Ofertas">✓ Best Price Deals</span>
            <span data-en="✓ Global Selection" data-es="✓ Selección Global">✓ Global Selection</span>
        </div>
                <form class="live-search-bar" onsubmit="searchGlobalHotels(event)">
            <input type="text" id="globalDest" required placeholder="Where are you going? (e.g. Paris, Tokyo, Madrid)" data-placeholder-en="Where are you going? (e.g. Paris, Tokyo, Madrid)" data-placeholder-es="¿A dónde viajas? (ej. París, Tokio, Madrid)">
            <input type="date" id="checkIn" title="Check-in">
            <input type="date" id="checkOut" title="Check-out">
            <select id="guests">
                <option value="1" data-en="1 Guest" data-es="1 Huésped">1 Guest</option>
                <option value="2" selected data-en="2 Guests" data-es="2 Huéspedes">2 Guests</option>
                <option value="3" data-en="3 Guests" data-es="3 Huéspedes">3 Guests</option>
                <option value="4" data-en="4+ Guests" data-es="4+ Huéspedes">4+ Guests</option>
            </select>
            <button type="submit" class="live-search-btn" data-en="Search Deals" data-es="Buscar Ofertas">Search Deals</button>
        </form>
    </section>

    <main class="container" id="featured">
        <div class="top-bar">
            <div>
                <h2 class="section-title" data-en="Trending Global Stays" data-es="Alojamientos Tendencia Mundial">Trending Global Stays</h2>
                <p class="section-sub" data-en="Curated accommodations selected for comfort, location, and value." data-es="Alojamientos seleccionados por su comodidad, ubicación y precio.">Curated accommodations selected for comfort, location, and value.</p>
            </div>
            <div class="filter-tabs">
                <button class="filter-btn active" onclick="setRegion('all', this)" data-en="All Regions" data-es="Todas">All Regions</button>
                <button class="filter-btn" onclick="setRegion('europe', this)" data-en="Europe" data-es="Europa">Europe</button>
                <button class="filter-btn" onclick="setRegion('americas', this)" data-en="Americas" data-es="América">Americas</button>
                <button class="filter-btn" onclick="setRegion('asia', this)" data-en="Asia" data-es="Asia">Asia</button>
            </div>
        </div>

        <div class="grid">
            {cards_html}
            <p id="noResults" class="no-results" data-en="No stays found matching your search. Try another city or region." data-es="No se encontraron alojamientos con esa búsqueda. Prueba otra ciudad o región.">No stays found matching your search. Try another city or region.</p>
        </div>
    </main>

    <footer>
        <p><strong>&copy; 2026 FleezyGo.com.</strong> <span data-en="All rights reserved. Founded & Led by Junior Carrero (CEO)." data-es="Todos los derechos reservados. Fundado y dirigido por Junior Carrero (CEO).">All rights reserved. Founded & Led by Junior Carrero (CEO).</span></p>
        <p style="font-size: 0.8rem; margin-top: 0.8rem;" data-en="Affiliate Disclosure: FleezyGo participates in travel affiliate programs. When you book through our links, we may earn a small commission at no extra cost to you." data-es="Divulgación de Afiliados: FleezyGo participa en programas de afiliados de viajes. Cuando reservas a través de nuestros enlaces, podemos ganar una pequeña comisión sin costo adicional para ti.">Affiliate Disclosure: FleezyGo participates in travel affiliate programs. When you book through our links, we may earn a small commission at no extra cost to you.</p>
    </footer>

    <script>
        var currentLang = 'en';
        var currentRegion = 'all';

        window.addEventListener('DOMContentLoaded', function() {{
            var today = new Date();
            var t1 = new Date(today); t1.setDate(today.getDate() + 1);
            var t2 = new Date(today); t2.setDate(today.getDate() + 4);
            var ci = document.getElementById('checkIn');
            var co = document.getElementById('checkOut');
            if (ci) ci.value = t1.toISOString().split('T')[0];
            if (co) co.value = t2.toISOString().split('T')[0];
        }});

        function searchGlobalHotels(e) {{
            e.preventDefault();
            var dest = encodeURIComponent(document.getElementById('globalDest').value.trim());
            var ci = document.getElementById('checkIn').value;
            var co = document.getElementById('checkOut').value;
            var g = document.getElementById('guests').value;
            window.open('https://www.booking.com/searchresults.html?ss=' + dest + '&checkin=' + ci + '&checkout=' + co + '&group_adults=' + g, '_blank', 'noopener');
        }}

        function toggleLanguage() {{
            currentLang = (currentLang === 'en') ? 'es' : 'en';
            var btn = document.getElementById('langToggle');
            if (btn) btn.innerText = (currentLang === 'en') ? '🌐 ES' : '🌐 EN';
            
            var elementos = document.querySelectorAll('[data-en]');
            for (var i = 0; i < elementos.length; i++) {{
                var el = elementos[i];
                var texto = el.getAttribute('data-' + currentLang);
                if (texto) el.innerText = texto;
            }}
            
            var searchInput = document.getElementById('globalDest');
            if (searchInput) {{
                searchInput.placeholder = searchInput.getAttribute('data-placeholder-' + currentLang);
            }}
        }}

        function setRegion(region, btn) {{
            currentRegion = region;
            var botones = document.querySelectorAll('.filter-btn');
            for (var i = 0; i < botones.length; i++) {{
                botones[i].classList.remove('active');
            }}
            if (btn) btn.classList.add('active');
            
            var cards = document.querySelectorAll('.card');
            var visible = 0;
            for (var j = 0; j < cards.length; j++) {{
                var card = cards[j];
                var cardReg = card.getAttribute('data-region');
                if (currentRegion === 'all' || cardReg === currentRegion) {{
                    card.style.display = 'flex';
                    visible++;
                }} else {{
                    card.style.display = 'none';
                }}
            }}
            
            var noRes = document.getElementById('noResults');
            if (noRes) noRes.style.display = (visible === 0) ? 'block' : 'none';
        }}
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Exito total: index.html limpio generado.")




