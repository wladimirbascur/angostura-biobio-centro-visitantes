// Pequeña lógica para cambiar la imagen principal cuando se hace click en una miniatura
document.addEventListener('DOMContentLoaded', function () {
  const thumbs = document.querySelectorAll('.thumb');
  const main = document.getElementById('main-image');
  if (!thumbs || !main) return;
  thumbs.forEach(t => {
    t.addEventListener('click', () => {
      const src = t.getAttribute('data-src');
      main.setAttribute('src', src);
    });
  });
});

// Smooth scroll for SVG map links to internal anchors
document.addEventListener('DOMContentLoaded', function () {
  const svgLinks = document.querySelectorAll('.site-map a[href^="#"]');
  svgLinks.forEach(a => {
    a.addEventListener('click', function (ev) {
      ev.preventDefault();
      const targetId = this.getAttribute('href').slice(1);
      const target = document.getElementById(targetId);
      if (target) {
        target.scrollIntoView({behavior: 'smooth', block: 'start'});
      }
    });
  });
});

// Navbar que desaparece al hacer scroll hacia abajo
document.addEventListener('DOMContentLoaded', function () {
  const header = document.querySelector('.site-header');
  if (!header) return;

  let lastScrollTop = 0;
  let scrollTimeout;
  
  window.addEventListener('scroll', function() {
    clearTimeout(scrollTimeout);
    
    scrollTimeout = setTimeout(() => {
      const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
      
      if (scrollTop > lastScrollTop && scrollTop > 100) {
        // Scroll hacia abajo - ocultar navbar
        header.style.transform = 'translateY(-100%)';
      } else {
        // Scroll hacia arriba - mostrar navbar
        header.style.transform = 'translateY(0)';
      }
      
      lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
    }, 10);
  }, false);
});

// Mapa Interactivo de Angostura
document.addEventListener('DOMContentLoaded', function () {
  const mapContainer = document.getElementById('interactive-map');
  if (!mapContainer) return;

  // Verificar si Leaflet está disponible
  if (typeof L === 'undefined') {
    console.error('Leaflet no está cargado');
    mapContainer.innerHTML = '<p style="text-align:center; padding:40px; color:#999;">Cargando mapa...</p>';
    return;
  }

  // Inicializar el mapa centrado en Angostura del Biobío
  const map = L.map('interactive-map').setView([37.4244, 71.4859], 11); 

  // Añadir capa de mosaico (tile layer)
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© OpenStreetMap contributors',
    maxZoom: 19,
  }).addTo(map);

  // Icono personalizado para puntos principales
  const iconoPrincipal = L.icon({
    iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-red.png',
    shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/0.7.7/images/marker-shadow.png',
    iconSize: [25, 41],
    iconAnchor: [12, 41],
    popupAnchor: [1, -34],
    shadowSize: [41, 41]
  });

  const iconoSecundario = L.icon({
    iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-blue.png',
    shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/0.7.7/images/marker-shadow.png',
    iconSize: [25, 41],
    iconAnchor: [12, 41],
    popupAnchor: [1, -34],
    shadowSize: [41, 41]
  });

  const iconoVerde = L.icon({
    iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-green.png',
    shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/0.7.7/images/marker-shadow.png',
    iconSize: [25, 41],
    iconAnchor: [12, 41],
    popupAnchor: [1, -34],
    shadowSize: [41, 41]
  });

  // Marcador principal - Angostura del Biobío
  const angosturaMarker = L.marker([-37.6800, -71.9700], {icon: iconoPrincipal}).addTo(map);
  angosturaMarker.bindPopup(`
    <div style="text-align: center;">
      <h3 style="margin: 0 0 8px 0; color: #d32f2f;">🏞️ Angostura del Biobío</h3>
      <p style="margin: 5px 0;"><strong>Tour de la Energía y Naturaleza</strong></p>
      <p style="margin: 5px 0; font-size: 0.9em;">Quilaco - Santa Bárbara</p>
      <p style="margin: 8px 0 0 0; font-size: 0.85em; color: #666;">📍 Punto de encuentro principal</p>
    </div>
  `).openPopup();

  // Central Hidroeléctrica Angostura (Colbún)
  const colbunMarker = L.marker([-37.712222, -71.816389], {icon: iconoSecundario}).addTo(map);
  colbunMarker.bindPopup(`
    <div style="text-align: center;">
      <h3 style="margin: 0 0 8px 0; color: #1976d2;">⚡ Central Angostura</h3>
      <p style="margin: 5px 0;">Central Hidroeléctrica Colbún</p>
      <p style="margin: 5px 0; font-size: 0.9em;"><strong>Tour de la Energía</strong></p>
      <p style="margin: 5px 0; font-size: 0.85em;">Potencia: 316 MW</p>
    </div>
  `);

  // Embalse Angostura
  const embalseMarker = L.marker([-37.7100, -71.9500], {icon: iconoVerde}).addTo(map);
  embalseMarker.bindPopup(`
    <div style="text-align: center;">
      <h3 style="margin: 0 0 8px 0; color: #388e3c;">🌊 Embalse Angostura</h3>
      <p style="margin: 5px 0;">Lago artificial del Río Biobío</p>
      <p style="margin: 5px 0; font-size: 0.9em;">Ideal para fotografía y naturaleza</p>
    </div>
  `);

  // Mirador Angostura
  const miradorMarker = L.marker([-37.6650, -71.9600], {icon: iconoVerde}).addTo(map);
  miradorMarker.bindPopup(`
    <div style="text-align: center;">
      <h3 style="margin: 0 0 8px 0; color: #388e3c;">👁️ Mirador Angostura</h3>
      <p style="margin: 5px 0;">Vista panorámica del valle</p>
      <p style="margin: 5px 0; font-size: 0.9em;">📸 Punto fotográfico destacado</p>
    </div>
  `);

  // Sendero del Río Biobío
  const senderoMarker = L.marker([-37.6900, -71.9300], {icon: iconoVerde}).addTo(map);
  senderoMarker.bindPopup(`
    <div style="text-align: center;">
      <h3 style="margin: 0 0 8px 0; color: #388e3c;">🥾 Sendero Río Biobío</h3>
      <p style="margin: 5px 0;">Trekking y naturaleza</p>
      <p style="margin: 5px 0; font-size: 0.9em;">Dificultad: Media | 2-3 horas</p>
    </div>
  `);

  // Zona de Camping
  const campingMarker = L.marker([-37.6750, -71.9800], {icon: iconoVerde}).addTo(map);
  campingMarker.bindPopup(`
    <div style="text-align: center;">
      <h3 style="margin: 0 0 8px 0; color: #388e3c;">⛺ Zona de Camping</h3>
      <p style="margin: 5px 0;">Área habilitada para acampar</p>
      <p style="margin: 5px 0; font-size: 0.9em;">Contactar para reservas</p>
    </div>
  `);

  // Añadir círculo para mostrar área de influencia
  const circle = L.circle([-37.6800, -71.9700], {
    color: 'red',
    fillColor: '#f03',
    fillOpacity: 0.1,
    radius: 3000
  }).addTo(map);
});
