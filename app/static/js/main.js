// main.js — Türkiye Gezi Defteri · Premium Map Logic

let globeInstance = null;
window.globeInstance = null;
let currentCitiesData = [];
window.currentCitiesData = [];

// ── City Emoji Map ──────────────────────────────────────────────
const cityEmojis = {
    "adana":"🥙","adiyaman":"⛰️","afyonkarahisar":"🌭","agri":"🏔️","amasya":"🍎",
    "ankara":"🏛️","antalya":"🏖️","artvin":"🌲","aydin":"🍇","balikesir":"🧀",
    "bilecik":"🏺","bingol":"🍯","bitlis":"🏰","bolu":"🌲","burdur":"🌊",
    "bursa":"⛷️","canakkale":"🐎","cankiri":"🧂","corum":"🌰","denizli":"🐓",
    "diyarbakir":"🍉","edirne":"🕌","elazig":"🍇","erzincan":"🧀","erzurum":"⛷️",
    "eskisehir":"🚣","gaziantep":"🥜","giresun":"🌰","gumushane":"🍎","hakkari":"🏔️",
    "hatay":"🧀","isparta":"🌹","mersin":"🍋","istanbul":"🌉","izmir":"🕰️",
    "kars":"🧀","kastamonu":"🧄","kayseri":"🏔️","kirklareli":"🌻","kirsehir":"🏛️",
    "kocaeli":"🏭","konya":"🕌","kutahya":"🏺","malatya":"🍑","manisa":"🍇",
    "kahramanmaras":"🍦","mardin":"🏰","mugla":"🏖️","mus":"🌷","nevsehir":"🎈",
    "nigde":"🍎","ordu":"🌰","rize":"🫖","sakarya":"🚜","samsun":"🚢",
    "siirt":"🥜","sinop":"🏰","sivas":"🐕","tekirdag":"🍇","tokat":"🍃",
    "trabzon":"🐟","tunceli":"🧄","sanliurfa":"🌶️","usak":"🏺","van":"🐈",
    "yozgat":"🌲","zonguldak":"⛏️","aksaray":"🏰","bayburt":"🏰","karaman":"🐑",
    "kirikkale":"🏭","batman":"🛢️","sirnak":"🏔️","bartin":"🌊","ardahan":"🧀",
    "igdir":"🍎","yalova":"🌸","karabuk":"🌲","kilis":"🍇","osmaniye":"🥜",
    "duzce":"🌲"
};

const VISITED_COLOR    = '#0ea5e9'; // Premium Azure Blue
const UNVISITED_COLOR  = '#1a2540';
const PATH_STROKE      = 'rgba(255,255,255,0.06)';
const PATH_STROKE_HVR  = 'rgba(255,255,255,0.3)';

function initMap() {
    const svgTurkey          = document.getElementById('svg-turkey');
    const focusOverlay       = document.getElementById('city-focus-overlay');
    const focusSvg           = document.getElementById('focus-city-svg');
    const focusName          = document.getElementById('focus-city-name');
    const focusEmoji         = document.getElementById('focus-city-emoji');
    const focusHighlights    = document.getElementById('focus-city-highlights');
    const focusPlans         = document.getElementById('focus-city-plans');
    const focusPlansContainer= document.getElementById('focus-plans-container');
    const viewCityBtn        = document.getElementById('view-city-btn');
    const closeFocusBtn      = document.getElementById('close-focus-overlay');
    const btnView2d          = document.getElementById('btn-view-2d');
    const btnView3d          = document.getElementById('btn-view-3d');
    const globeContainer     = document.getElementById('globe-container');
    const mapWrapper         = document.getElementById('main-map-wrapper');

    if (!svgTurkey) return;

    svgTurkey.querySelectorAll('path').forEach(p => {
        p.style.fill        = UNVISITED_COLOR;
        p.style.stroke      = PATH_STROKE;
        p.style.strokeWidth = '0.5';
        p.style.transition  = 'all 0.35s ease';
    });

    const closeOverlay = () => {
        if (mapWrapper) mapWrapper.classList.remove('blur-map');
        if (focusOverlay) focusOverlay.style.display = 'none';
    };

    if (closeFocusBtn) closeFocusBtn.addEventListener('click', e => { e.stopPropagation(); closeOverlay(); });
    if (focusOverlay) focusOverlay.addEventListener('click', e => { if (e.target === focusOverlay) closeOverlay(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') closeOverlay(); });

    const cityElements = Array.from(svgTurkey.querySelectorAll('g[id]'));
    cityElements.forEach(cityGroup => {
        const slug = cityGroup.id;
        const cityName = cityGroup.getAttribute('data-city-name');
        if (!cityName) return;

        try {
            const bbox = cityGroup.getBBox();
            if (bbox.width > 0) {
                let cx = bbox.x + bbox.width  / 2;
                let cy = bbox.y + bbox.height / 2;
                if (slug === 'istanbul')  { cx -= 15; cy += 12; }
                if (slug === 'canakkale') { cx += 15; cy += 12; }
                cityGroup.style.transformOrigin = `${cx}px ${cy}px`;

                const emojiEl = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                emojiEl.setAttribute('x', cx); emojiEl.setAttribute('y', cy - 2);
                emojiEl.setAttribute('text-anchor', 'middle');
                emojiEl.textContent = cityEmojis[slug] || '📍';
                emojiEl.setAttribute('style', 'font-size:9px;pointer-events:none;opacity:0.75;');

                const textEl = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                textEl.setAttribute('x', cx); textEl.setAttribute('y', cy + 10);
                textEl.setAttribute('text-anchor', 'middle');
                textEl.textContent = cityName;
                textEl.setAttribute('style', 'fill:rgba(255,255,255,0.35);font-size:6px;font-family:Plus Jakarta Sans,Inter,sans-serif;font-weight:500;pointer-events:none;');

                cityGroup.appendChild(emojiEl);
                cityGroup.appendChild(textEl);
            }
        } catch (_) {}

        cityGroup.addEventListener('mouseenter', () => {
            cityGroup.style.transform = 'scale(1.07)';
            cityGroup.style.filter    = `drop-shadow(0 0 12px ${VISITED_COLOR}55)`;
            cityGroup.querySelectorAll('path').forEach(p => { p.style.stroke = PATH_STROKE_HVR; });
        });
        cityGroup.addEventListener('mouseleave', () => {
            cityGroup.style.transform = 'scale(1)';
            cityGroup.style.filter    = 'none';
            cityGroup.querySelectorAll('path').forEach(p => { p.style.stroke = PATH_STROKE; });
        });
    });

    if (!window.apiCitiesUrl) return;

    fetch(window.apiCitiesUrl)
        .then(res => res.json())
        .then(data => {
            currentCitiesData = data;
            window.currentCitiesData = data;
            const cityDataMap = {};
            data.forEach(c => { cityDataMap[c.slug] = c; });

            cityElements.forEach(cityGroup => {
                const slug     = cityGroup.id;
                const cityFromDB = cityDataMap[slug];
                const isVisited  = cityFromDB && cityFromDB.visited;

                if (isVisited) {
                    cityGroup.classList.add('visited');
                    cityGroup.querySelectorAll('path').forEach(p => {
                        p.style.fill = VISITED_COLOR;
                        p.style.stroke = 'rgba(255,255,255,0.15)';
                    });
                }

                cityGroup.addEventListener('click', e => {
                    e.stopPropagation();
                    if (!focusOverlay || !focusSvg || !focusName || !mapWrapper) return;
                    try {
                        focusSvg.innerHTML = '';
                        const bbox = cityGroup.getBBox();
                        const pad  = 18;
                        focusSvg.setAttribute('viewBox', `${bbox.x - pad} ${bbox.y - pad} ${bbox.width + pad*2} ${bbox.height + pad*2}`);

                        cityGroup.querySelectorAll('path').forEach(p => {
                            const clone = p.cloneNode(true);
                            clone.style.fill        = isVisited ? VISITED_COLOR : '#2d3f5c';
                            clone.style.stroke      = isVisited ? 'rgba(255,255,255,0.4)' : 'rgba(255,255,255,0.2)';
                            clone.style.strokeWidth = (bbox.width / 50).toFixed(1);
                            focusSvg.appendChild(clone);
                        });

                        const cityName = cityGroup.getAttribute('data-city-name');
                        if (focusEmoji) focusEmoji.textContent = cityEmojis[slug] || '📍';
                        focusName.textContent = cityName;

                        // ☁️ Fetch live weather
                        fetchCityWeather(cityName, cityGroup, isVisited);

                        if (focusHighlights) {
                            if (cityFromDB && cityFromDB.highlights && cityFromDB.highlights.length > 0) {
                                focusHighlights.innerHTML = cityFromDB.highlights.map(h => `<span class="highlight-tag" style="background:${VISITED_COLOR}15;color:${VISITED_COLOR};border-color:${VISITED_COLOR}30;">${h}</span>`).join('');
                            } else {
                                focusHighlights.innerHTML = `<span class="text-white-50 small opacity-50">Henüz anı eklenmemiş.</span>`;
                            }
                        }

                        if (viewCityBtn) viewCityBtn.onclick = () => { window.location.href = `/cities/${slug}?name=${encodeURIComponent(cityName)}`; };
                        mapWrapper.classList.add('blur-map');
                        focusOverlay.style.display = 'flex';
                    } catch (err) { console.error('Overlay error:', err); }
                });
            });

            const visitedCount = data.filter(c => c.visited).length;
            const percentage = Math.round((visitedCount / 81) * 100);
            if (document.getElementById('stat-visited-count')) document.getElementById('stat-visited-count').textContent = visitedCount;
            if (document.getElementById('stat-percentage')) document.getElementById('stat-percentage').textContent = `%${percentage}`;
            if (document.getElementById('stat-progress-bar')) {
                document.getElementById('stat-progress-bar').style.width = percentage + '%';
                document.getElementById('stat-progress-bar').style.background = `linear-gradient(90deg, ${VISITED_COLOR}, #00f2ff)`;
            }
        });

    if (btnView2d && btnView3d) {
        btnView2d.addEventListener('click', () => {
            btnView2d.classList.add('active'); btnView3d.classList.remove('active');
            if (mapWrapper) mapWrapper.style.display = 'flex';
            if (globeContainer) globeContainer.style.display = 'none';
        });
        btnView3d.addEventListener('click', () => {
            btnView3d.classList.add('active'); btnView2d.classList.remove('active');
            if (mapWrapper) mapWrapper.style.display = 'none';
            if (globeContainer) globeContainer.style.display = 'block';
            if (!globeInstance) { initGlobe(); } else { updateGlobeData(); }
        });
    }
}

function buildGlobeData() {
    const visitedCities = currentCitiesData.filter(c => c.visited && c.latitude !== 0 && c.latitude !== null);
    visitedCities.sort((a, b) => {
        const d1 = a.first_visited_at ? new Date(a.first_visited_at).getTime() : 0;
        const d2 = b.first_visited_at ? new Date(b.first_visited_at).getTime() : 0;
        return d1 - d2 || a.id - b.id;
    });

    // ── 1. Cyber Points (3 layered rings per city for radar pulse) ──
    const pointsData = [];
    visitedCities.forEach(c => {
        // Core beacon
        pointsData.push({ lat: c.latitude, lng: c.longitude, size: 0.35, color: '#00E5FF', altitude: 0.01, label: `<b>${c.name}</b>`, slug: c.slug });
        // Radar ring 1
        pointsData.push({ lat: c.latitude, lng: c.longitude, size: 0.6,  color: 'rgba(0,229,255,0.4)', altitude: 0.005, label: '' });
        // Radar ring 2
        pointsData.push({ lat: c.latitude, lng: c.longitude, size: 1.0,  color: 'rgba(0,229,255,0.15)', altitude: 0.002, label: '' });
    });

    // ── 3. Animated Arcs (shooting-star data streams) ──
    const arcsData = [];
    for (let i = 0; i < visitedCities.length - 1; i++) {
        arcsData.push({
            startLat: visitedCities[i].latitude,
            startLng: visitedCities[i].longitude,
            endLat:   visitedCities[i+1].latitude,
            endLng:   visitedCities[i+1].longitude,
            color: ['#00E5FF', '#ffffff', '#00B4D8', '#00E5FF']
        });
    }

    return { visitedCities, pointsData, arcsData };
}

function initGlobe() {
    const globeEl = document.getElementById('globe-viz');
    if (!globeEl) return;

    const { pointsData, arcsData } = buildGlobeData();

    // ── 1. Cyber / Holographic Globe ──
    globeInstance = Globe()(globeEl)
        .globeImageUrl('//unpkg.com/three-globe/example/img/earth-night.jpg')
        .backgroundImageUrl('//unpkg.com/three-globe/example/img/night-sky.png')
        // Neon-cyan atmosphere aura
        .showAtmosphere(true)
        .atmosphereColor('#00E5FF')
        .atmosphereAltitude(0.18)
        // ── 2. Radar Rings (multi-layer points) ──
        .pointsData(pointsData)
        .pointLat('lat').pointLng('lng')
        .pointColor('color').pointRadius('size')
        .pointAltitude('altitude')
        .pointLabel('label')
        .onPointClick(d => { if (d.slug) window.location.href = `/cities/${d.slug}`; })
        // ── 3. Shooting-Star Arcs ──
        .arcsData(arcsData)
        .arcColor('color')
        .arcDashLength(0.08)         // short bright dash = shooting star head
        .arcDashGap(0.92)            // long gap = space between stars
        .arcDashAnimateTime(1800)    // speed: 1.8s per cycle
        .arcWidth(0.8)
        .arcAltitude(0.35)
        .arcStroke(null);            // use color opacity for glow
    window.globeInstance = globeInstance;

    // ── Apply wireframe/dark material to the globe sphere ──
    setTimeout(() => {
        try {
            const mesh = globeInstance.scene().children.find(c => c.type === 'Mesh' && c.geometry && c.geometry.type === 'SphereGeometry');
            if (mesh && mesh.material) {
                const THREE = globeInstance._threeObj ? globeInstance._threeObj.constructor : null;
                // Make globe dark with subtle blue tint
                mesh.material.color = { r: 0.02, g: 0.06, b: 0.12 };
                mesh.material.emissive = { r: 0, g: 0.04, b: 0.1 };
                mesh.material.roughness = 1;
                mesh.material.metalness = 0;
                mesh.material.needsUpdate = true;
            }
        } catch(_) {}
    }, 200);

    globeInstance.pointOfView({ lat: 39, lng: 35, altitude: 1.8 }, 1200);
    globeInstance.controls().autoRotate = true;
    globeInstance.controls().autoRotateSpeed = 0.4;

    // ── Pulsing radar animation: animate ring sizes ──
    _startRadarPulse();
}

// Animate radar rings by cycling point sizes over time
let _radarFrame = null;
function _startRadarPulse() {
    let t = 0;
    function pulse() {
        t += 0.02;
        if (!globeInstance) { _radarFrame = null; return; }
        try {
            const rawData = buildGlobeData();
            // Modulate outer ring sizes with a sine wave to create pulse
            const pulsed = rawData.pointsData.map((p, i) => {
                const role = i % 3; // 0=core, 1=ring1, 2=ring2
                if (role === 1) return { ...p, size: 0.6  + 0.3  * Math.sin(t + i) };
                if (role === 2) return { ...p, size: 1.0  + 0.5  * Math.sin(t + i + 1) };
                return p;
            });
            globeInstance.pointsData(pulsed);
        } catch(_) {}
        _radarFrame = requestAnimationFrame(pulse);
    }
    _radarFrame = requestAnimationFrame(pulse);
}

function updateGlobeData() {
    if (!globeInstance) return;
    const { pointsData, arcsData } = buildGlobeData();
    globeInstance.pointsData(pointsData).arcsData(arcsData);
}
window.updateGlobeData = updateGlobeData;

document.addEventListener('DOMContentLoaded', () => initMap());
if (document.readyState !== 'loading') initMap();

// ☁️ ── Weather Integration ─────────────────────────────────────
const WEATHER_COLORS = {
    sunny:         { fill: '#f59e0b', glow: 'rgba(245,158,11,0.4)',  label: '☀️ Güneşli'  },
    partly_cloudy: { fill: '#60a5fa', glow: 'rgba(96,165,250,0.35)', label: '⛅ Parçalı' },
    cloudy:        { fill: '#6b7280', glow: 'rgba(107,114,128,0.3)', label: '☁️ Bulutlu'  },
    fog:           { fill: '#9ca3af', glow: 'rgba(156,163,175,0.3)', label: '🌫️ Sisli'    },
    rain:          { fill: '#818cf8', glow: 'rgba(129,140,248,0.4)', label: '🌧️ Yağmurlu' },
    snow:          { fill: '#e0f2fe', glow: 'rgba(224,242,254,0.5)', label: '❄️ Karlı'    },
    storm:         { fill: '#c084fc', glow: 'rgba(192,132,252,0.5)', label: '⚡ Fırtınalı'  },
};

// Cache to avoid re-fetching within same session
const weatherCache = {};

function fetchCityWeather(cityName, cityGroupEl, isVisited) {
    const widget   = document.getElementById('weather-widget');
    const iconEl   = document.getElementById('weather-icon');
    const descEl   = document.getElementById('weather-desc');
    const tempEl   = document.getElementById('weather-temp');
    const humEl    = document.getElementById('weather-humidity');
    const windEl   = document.getElementById('weather-wind');

    // Show loading state
    if (widget) {
        widget.style.display = 'block';
        iconEl.textContent   = '⏳';
        descEl.textContent   = 'Hava durumu yükleniyor...';
        tempEl.textContent   = '—°C';
    }

    // Use cache if available
    if (weatherCache[cityName]) {
        _applyWeatherToUI(weatherCache[cityName], cityGroupEl, isVisited);
        return;
    }

    fetch(`/api/weather/${encodeURIComponent(cityName)}`)
        .then(r => r.json())
        .then(data => {
            if (!data.ok) throw new Error(data.error);
            weatherCache[cityName] = data;
            _applyWeatherToUI(data, cityGroupEl, isVisited);
        })
        .catch(err => {
            console.warn('Weather fetch failed:', err);
            if (widget) widget.style.display = 'none';
        });
}

function _applyWeatherToUI(data, cityGroupEl, isVisited) {
    const widget = document.getElementById('weather-widget');
    if (!widget) return;

    // Update widget text
    document.getElementById('weather-icon').textContent     = data.icon;
    document.getElementById('weather-desc').textContent     = data.desc;
    document.getElementById('weather-temp').textContent     = `${data.temp_c}°C`;
    document.getElementById('weather-humidity').textContent = `💧 ${data.humidity}%`;
    document.getElementById('weather-wind').textContent     = `💨 ${data.wind_kmph} km/s`;
    widget.style.display = 'block';

    // Apply weather-based border color to widget
    const wc = WEATHER_COLORS[data.category] || {};
    if (wc.glow) {
        widget.style.borderColor    = wc.glow;
        widget.style.boxShadow      = `0 0 20px ${wc.glow}`;
    }

    // Apply weather color effect on the map path for visited cities
    if (isVisited && cityGroupEl && wc.fill) {
        cityGroupEl.querySelectorAll('path').forEach(p => {
            p.style.fill   = wc.fill;
            p.style.filter = `drop-shadow(0 0 8px ${wc.glow})`;
        });
        // Revert to original after overlay closes
        const overlay = document.getElementById('city-focus-overlay');
        if (overlay) {
            const revertFn = () => {
                cityGroupEl.querySelectorAll('path').forEach(p => {
                    p.style.fill   = VISITED_COLOR;
                    p.style.filter = '';
                });
                overlay.removeEventListener('click', revertFn);
            };
            overlay.addEventListener('click', revertFn, { once: true });
        }
    }
}
