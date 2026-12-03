document.addEventListener('DOMContentLoaded', function () {
    const mapElement = document.getElementById('events-map');
    if (!mapElement || !window.L) {
        return;
    }

    const map = L.map(mapElement).setView([38.5598, 68.7870], 11);
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri'
    }).addTo(map);
    const events = document.querySelectorAll('.event-address[data-address]');
    const points = [];

    events.forEach(function (event) {
        fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q=' + encodeURIComponent(event.dataset.address))
            .then(function (response) {
                return response.json();
            })
            .then(function (results) {
                if (!results.length) {
                    return;
                }

                const point = [results[0].lat, results[0].lon];
                points.push(point);
                L.marker(point).addTo(map)
                    .bindPopup('<strong>' + event.dataset.title + '</strong><br>' + event.dataset.address);

                if (points.length === 1) {
                    map.setView(point, 14);
                } else {
                    map.fitBounds(points, { padding: [30, 30] });
                }
            });
    });
});
