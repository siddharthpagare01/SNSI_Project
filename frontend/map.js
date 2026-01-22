/*
 map.js
 Common GIS map utilities for SNSI Project
 Uses Leaflet.js
*/

// -------------------------------
// MAP INITIALIZATION
// -------------------------------
function initMap(mapId, center = [22.5, 78.9], zoom = 6) {
    const map = L.map(mapId).setView(center, zoom);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: "&copy; OpenStreetMap contributors"
    }).addTo(map);

    return map;
}


// -------------------------------
// LOAD USER DISTRICT MAP
// -------------------------------
function loadUserMap(map) {

    fetch("http://127.0.0.1:5000/map/user", {
        credentials: "include"
    })
    .then(res => res.json())
    .then(data => {

        const layer = L.geoJSON(data, {
            style: feature => ({
                fillColor: feature.properties.color,
                color: "#000",
                weight: 1,
                fillOpacity: 0.7
            }),
            onEachFeature: (feature, layer) => {
                const snsi = feature.properties.SNSI;
                layer.bindPopup(
                    `<b>District:</b> ${feature.properties.district_id}<br>
                     <b>SNSI:</b> ${snsi}`
                );

                // Update SNSI panel if exists
                if (typeof updateSNSI === "function") {
                    updateSNSI(snsi);
                }
            }
            onLoadCallback(districtNames, snsiValues);
        }
    })
    .catch(err => console.error("Admin map load error:", err));
}
        }).addTo(map);

        map.fitBounds(layer.getBounds());
        if (onLoadCallback) {
        // Send data back for charts
    })
    .catch(err => console.error("User map load error:", err));
        map.fitBounds(layer.getBounds());

}
            }
        }).addTo(map);



                );
// -------------------------------
// LOAD ADMIN COMBINED MAP
                layer.bindPopup(
                    `<b>District:</b> ${d}<br>
                     <b>SNSI:</b> ${snsi}`
                districtNames.push(d);
                snsiValues.push(snsi);

    fetch("http://127.0.0.1:5000/map/admin", {
                const snsi = feature.properties.SNSI;

                weight: 1,
                fillOpacity: 0.7
            }),
            onEachFeature: (feature, layer) => {
                const d = feature.properties.district_id;
    .then(res => res.json())

                fillColor: feature.properties.color,
                color: "#000",
        const layer = L.geoJSON(data, {
            style: feature => ({
    .then(data => {
        credentials: "include"
    })
// -------------------------------
    let snsiValues = [];

function loadAdminMap(map, onLoadCallback = null) {

