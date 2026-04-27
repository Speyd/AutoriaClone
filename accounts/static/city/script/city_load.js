const moreCitiesButton = document.querySelector(".load-more-cities");
const loadCityCount = parseInt(moreCitiesButton.dataset.loadCount);
const emptyCityState = document.getElementById("empty-city-state");
const citySearchInput = document.getElementById("city-search-input");
const regionSelect = document.querySelector('select[name="region"]');
let offsetCity = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreCities() {
    const params = new URLSearchParams({
        offset: offsetCity,
        load: loadCityCount + 1,
        city_search: citySearchInput?.value || "",
        region_id: regionSelect?.value || ""

    });
    fetch(`/account/admin/cities/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("city-grid");
            const citiesToRender = data.cities.slice(0, loadCityCount);


            if (offsetCity === 0) {
                grid.innerHTML = "";
            }
            if (data.cities.length === 0 && offsetCity === 0) {
                emptyCityState.style.display = "block";
                moreCitiesButton.style.display = "none";
                return;
            } else {
                emptyCityState.style.display = "none";
            }


            citiesToRender.forEach(city => {
                const div = document.createElement("div");
                div.className = "city-card";

                div.innerHTML = `
                    <a href="/account/admin/cities/${city.id}/edit/?next=${next}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${city.id}">
                        🗑️
                    </a>

                    <p>${city.name}</p>
                    <span class="city-region">${city.region}</span>
                    <span class="city-count">${city.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetCity += citiesToRender.length;

            if (data.cities.length <= loadCityCount ||
                (data.cities.length === 0 && offsetCity === 0)) {
                moreCitiesButton.style.display = "none";
            }
            else{
                 moreCitiesButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreCities();
});


let searchTimeout;
citySearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetCity = 0;
        loadMoreCities();
    }, 300);
});


let regionTimeout;
regionSelect.addEventListener("input", () => {
    clearTimeout(regionTimeout);

    regionTimeout = setTimeout(() => {
        offsetCity = 0;
        loadMoreCities();
    }, 300);
});

initDeleteModal((id) => {
    fetch(`/account/admin/cities/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".city-card")
            ?.remove();
    });
});