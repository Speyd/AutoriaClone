const moreFuelsButton = document.querySelector(".load-more-fuels");
const loadFuelCount = parseInt(moreFuelsButton.dataset.loadCount);
const emptyFuelState = document.getElementById("empty-fuel-state");
const fuelSearchInput = document.getElementById("fuel-search-input");
let offsetFuel = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreFuels() {
    const params = new URLSearchParams({
        offset: offsetFuel,
        load: loadFuelCount + 1,
        fuel_search: fuelSearchInput?.value || ""
    });
    fetch(`/account/admin/fuels/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("fuel-grid");
            const fuelsToRender = data.fuels.slice(0, loadFuelCount);


            if (offsetFuel === 0) {
                grid.innerHTML = "";
            }
            if (data.fuels.length === 0 && offsetFuel === 0) {
                emptyFuelState.style.display = "block";
                moreFuelsButton.style.display = "none";
                return;
            } else {
                emptyFuelState.style.display = "none";
            }


            fuelsToRender.forEach(fuel => {
                const div = document.createElement("div");
                div.className = "fuel-card";

                div.innerHTML = `
                    <a href="/account/admin/fuels/${fuel.id}/edit/?next=${next}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${fuel.id}">
                        🗑️
                    </a>

                    <p>${fuel.name}</p>
                    <span class="fuel-count">${fuel.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetFuel += fuelsToRender.length;

            if (data.fuels.length <= loadFuelCount ||
                (data.fuels.length === 0 && offsetFuel === 0)) {
                moreFuelsButton.style.display = "none";
            }
            else{
                 moreFuelsButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreFuels();
});


let searchTimeout;
fuelSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetFuel = 0;
        loadMoreFuels();
    }, 300);
});

initDeleteModal((id) => {
    fetch(`/account/admin/fuels/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".fuel-card")
            ?.remove();
    });
});