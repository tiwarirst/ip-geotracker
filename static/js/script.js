document.getElementById("ipForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const ip = document.getElementById("ip").value;

    const formData = new FormData();
    formData.append("ip", ip);

    const res = await fetch("/track", {
        method: "POST",
        body: formData
    });
    const data = await res.json();

    if(data.status === "fail"){
        document.getElementById("result").innerHTML = `<p>${data.message}</p>`;
        return;
    }

    const info = `
        <p><b>IP:</b> ${data.query}</p>
        <p><b>Country:</b> ${data.country}</p>
        <p><b>Region:</b> ${data.regionName}</p>
        <p><b>City:</b> ${data.city}</p>
        <p><b>ISP:</b> ${data.isp}</p>
        <p><b>Lat:</b> ${data.lat}, <b>Lon:</b> ${data.lon}</p>
    `;
    document.getElementById("result").innerHTML = info;

    // Show on map
    var map = L.map('map').setView([data.lat, data.lon], 10);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);
    L.marker([data.lat, data.lon]).addTo(map)
        .bindPopup(`${data.city}, ${data.country}`)
        .openPopup();
});
