document.addEventListener("DOMContentLoaded", function() {
    const cityRegionMap = {};
    const citiesData = JSON.parse(document.getElementById("cities_data").textContent);

    citiesData.forEach(c => {
        cityRegionMap[c.name] = c.region.name;
    });

    const cityInput = document.querySelector('input[name="city"]');
    const regionInput = document.querySelector('input[name="region"]');

    cityInput.addEventListener("input", function() {
        regionInput.value = cityRegionMap[cityInput.value] || "";
    });
});