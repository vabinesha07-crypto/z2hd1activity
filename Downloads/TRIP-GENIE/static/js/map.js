const mapElement = document.getElementById("map");
if (mapElement && window.L) {
  const lat = Number(mapElement.dataset.lat);
  const lon = Number(mapElement.dataset.lon);
  if (Number.isFinite(lat) && Number.isFinite(lon)) {
    const map = L.map("map").setView([lat, lon], 11);
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);
    L.marker([lat, lon]).addTo(map).bindPopup("Your destination").openPopup();
  }
}
