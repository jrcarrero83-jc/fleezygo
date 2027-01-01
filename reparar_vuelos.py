import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Limpiar cualquier intento anterior de pestañas, formulario o script de vuelos
html = re.sub(r'<div class="search-tabs">.*?</div>\s*', '', html, flags=re.DOTALL)
html = re.sub(r'<form class="flight-search-bar".*?</form>\s*', '', html, flags=re.DOTALL)
html = re.sub(r'id="staysSearchForm"\s*', '', html)
html = re.sub(r'<script>\s*\(function\(\)\s*\{\s*var today = new Date\(\);\s*var t1 = new Date\(today\);.*?searchGlobalFlights.*?</script>\s*', '', html, flags=re.DOTALL)

# 2. Asegurar CSS limpio
css_vuelos = """
        .search-tabs { display: inline-flex; background: rgba(255,255,255,0.08); padding: 0.35rem; border-radius: 12px; gap: 0.4rem; margin: 1.8rem auto 0.85rem; border: 1px solid rgba(255,255,255,0.12); }
        .search-tab-btn { background: transparent; color: #cbd5e1; border: none; padding: 0.6rem 1.35rem; border-radius: 9px; font-weight: 700; font-size: 0.95rem; cursor: pointer; transition: all 0.2s; }
        .search-tab-btn.active { background: var(--accent); color: #fff; box-shadow: 0 4px 12px rgba(249, 115, 22, 0.35); }
        .flight-search-bar { background: #ffffff; padding: 0.7rem; border-radius: 14px; max-width: 1020px; margin: 0 auto; display: none; grid-template-columns: 1.5fr 1.5fr 1.1fr 1.1fr 0.95fr 1.2fr; gap: 0.6rem; box-shadow: 0 12px 30px rgba(0,0,0,0.3); }
        .flight-search-bar input, .flight-search-bar select { width: 100%; padding: 0.85rem 0.9rem; border: 1px solid #e2e8f0; border-radius: 9px; font-size: 0.95rem; color: var(--primary); outline: none; background: #f8fafc; }
        @media (max-width: 900px) { .flight-search-bar { grid-template-columns: 1fr; } }
    </style>"""

if ".flight-search-bar" not in html:
    html = html.replace("</style>", css_vuelos, 1)

# 3. Insertar pestañas + id="staysSearchForm" justo en el buscador de hoteles
tabs_html = """<div class="search-tabs">
            <button type="button" class="search-tab-btn active" id="tabBtnStays" onclick="switchSearchTab('stays')" data-en="🏨 Stays" data-es="🏨 Alojamientos">🏨 Stays</button>
            <button type="button" class="search-tab-btn" id="tabBtnFlights" onclick="switchSearchTab('flights')" data-en="✈️ Flights" data-es="✈️ Vuelos">✈️ Flights</button>
        </div>
        <form id="staysSearchForm" class="live-search-bar" """

html = re.sub(r'<form[^>]*class="live-search-bar"\s*', tabs_html, html, count=1)

# 4. Insertar formulario de vuelos justo después del cierre </form> del buscador de hoteles
flight_form = """</form>
        <form class="flight-search-bar" id="flightsSearchForm" onsubmit="searchGlobalFlights(event)">
            <input type="text" id="flightFrom" required placeholder="From (e.g. Managua, MIA, MAD)" data-placeholder-en="From (e.g. Managua, MIA, MAD)" data-placeholder-es="Origen (ej. Managua, MIA, MAD)">
            <input type="text" id="flightTo" required placeholder="To (e.g. Madrid, Tokyo, Cancun)" data-placeholder-en="To (e.g. Madrid, Tokyo, Cancun)" data-placeholder-es="Destino (ej. Madrid, Tokio, Cancún)">
            <input type="date" id="flightDepart" required title="Depart">
            <input type="date" id="flightReturn" title="Return">
            <select id="flightPax">
                <option value="1" data-en="1 Adult" data-es="1 Adulto">1 Adult</option>
                <option value="2" data-en="2 Adults" data-es="2 Adultos">2 Adults</option>
                <option value="3" data-en="3 Adults" data-es="3 Adultos">3 Adults</option>
                <option value="4" data-en="4+ Adults" data-es="4+ Adultos">4+ Adults</option>
            </select>
            <button type="submit" class="live-search-btn" data-en="Search Flights" data-es="Buscar Vuelos">Search Flights</button>
        </form>"""

html = html.replace("</form>", flight_form, 1)

# 5. Insertar JavaScript limpio y funcional antes de </body>
js_clean = """
    <script>
        (function() {
            var today = new Date();
            var t1 = new Date(today); t1.setDate(today.getDate() + 1);
            var t2 = new Date(today); t2.setDate(today.getDate() + 4);
            var fd = document.getElementById('flightDepart');
            var fr = document.getElementById('flightReturn');
            if (fd) { fd.value = t1.toISOString().split('T')[0]; fd.min = today.toISOString().split('T')[0]; }
            if (fr) { fr.value = t2.toISOString().split('T')[0]; fr.min = today.toISOString().split('T')[0]; }
        })();

        function switchSearchTab(tab) {
            var sf = document.getElementById('staysSearchForm');
            var ff = document.getElementById('flightsSearchForm');
            var bs = document.getElementById('tabBtnStays');
            var bf = document.getElementById('tabBtnFlights');
            if (!sf || !ff) return;
            if (tab === 'flights') {
                sf.style.display = 'none';
                ff.style.display = 'grid';
                bf.classList.add('active');
                bs.classList.remove('active');
            } else {
                ff.style.display = 'none';
                sf.style.display = 'grid';
                bs.classList.add('active');
                bf.classList.remove('active');
            }
        }

        function searchGlobalFlights(e) {
            e.preventDefault();
            var o = document.getElementById('flightFrom').value.trim().toLowerCase().replace(/\\s+/g, '-');
            var d = document.getElementById('flightTo').value.trim().toLowerCase().replace(/\\s+/g, '-');
            var dep = document.getElementById('flightDepart').value;
            var ret = document.getElementById('flightReturn').value;
            var p = document.getElementById('flightPax').value;
            var u = 'https://kiwi.com' + encodeURIComponent(o) + '/' + encodeURIComponent(d) + '/' + dep + '/' + (ret ? ret : 'no-return') + '?adults=' + p;
            window.open(u, '_blank', 'noopener');
        }
    </script>
</body>"""

html = html.replace("</body>", js_clean, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("REPARACION_COMPLETADA")