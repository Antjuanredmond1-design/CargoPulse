var map = L.map('map').setView([43.0731, -89.4012], 12);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© OpenStreetMap contributors'
}).addTo(map);

var socket = io();

function updateMarkers(data) {
    data.carriers.forEach(c => {
        L.circleMarker([c.lat, c.lng], {
            radius: 8,
            color: c.status,
            fillColor: c.status,
            fillOpacity: 0.7
        }).addTo(map).bindPopup(c.name);
    });

    data.brokers.forEach(b => {
        L.circleMarker([b.lat, b.lng], {
            radius: 10,
            color: b.status,
            fillColor: b.status,
            fillOpacity: 0.7
        }).addTo(map).bindPopup(b.name);
    });
}

fetch("/api/status")
    .then(res => res.json())
    .then(data => updateMarkers(data));

setInterval(() => {
    socket.emit("request_update");
}, 5000);

socket.on("update_data", data => {
    updateMarkers(data);
});