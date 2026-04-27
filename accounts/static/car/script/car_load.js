const moreCarButton = document.querySelector(".load-more-cars");
const loadCarCount = parseInt(moreCarButton.dataset.loadCount);
const emptyCarState = document.getElementById("empty-car-state");
let offsetCar = 0;

const brandSelect = document.querySelector('select[name="brand"]');
const fuelSelect = document.querySelector('select[name="fuel"]');
const transmissionSelect = document.querySelector('select[name="transmission"]');
const regionSelect = document.querySelector('select[name="region"]');
const sortSelect = document.querySelector('select[name="sort"]');

const yearMinInput = document.querySelector('input[name="year_min"]');
const yearMaxInput = document.querySelector('input[name="year_max"]');
const priceMinInput = document.querySelector('input[name="price_min"]');
const priceMaxInput = document.querySelector('input[name="price_max"]');

const sellerSearch = document.querySelector('input[name="seller_search"]');
const isSold  = document.querySelector('select[name="is_sold"]');

const next = encodeURIComponent(window.location.href);

const root = document.getElementById("cars-root");
const userId = root.dataset.userId;

const endpoints = {
    profile: {
        loadMore: "/account/profile/cars/load-more/",
        edit: (id, next) => `/account/profile/cars/${id}/edit/?next=${next}`,
        delete: (id, next) => `/account/profile/cars/${id}/delete/?next=${next}`,
    },
    admin: {
        loadMore: "/account/admin/cars/load-more/",
        edit: (id, next) => `/account/admin/cars/${id}/edit/?next=${next}`,
        delete: (id, next) => `/account/admin/cars/${id}/delete/?next=${next}`,
    }
};


function loadMoreCars(reset = false) {
    const params = new URLSearchParams({
        offset: reset ? 0 : offsetCar,
        load: loadCarCount + 1,

        brand: brandSelect?.value || "",
        fuel: fuelSelect?.value || "",
        transmission: transmissionSelect?.value || "",
        region: regionSelect?.value || "",
        sort: sortSelect?.value || "",

        year_min: yearMinInput?.value || "",
        year_max: yearMaxInput?.value || "",
        price_min: priceMinInput?.value || "",
        price_max: priceMaxInput?.value || "",

        seller_search: sellerSearch?.value || "",
        is_sold: isSold?.value || "",

        user_id: userId,
    });

    fetch(`${endpoints[USER_MODE].loadMore}?${params.toString()}`)
        .then(res => res.json())
        .then(data => {
            const grid = document.getElementById("cars-grid");

            if (reset) {
                grid.innerHTML = "";
                offsetCar = 0;
            }
            if (data.cars.length === 0 && offsetCar === 0) {
                emptyCarState.style.display = "block";
                moreCarButton.style.display = "none";
                return;
            } else {
                emptyCarState.style.display = "none";
            }
           

            data.cars.forEach(car => {
                const div = document.createElement("div");
                div.className = "car-card";

                div.innerHTML = `
                    <a href="${endpoints[USER_MODE].edit(car.id, next)}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${car.id}">
                        🗑️
                    </a>

                    <a href="/car/${car.id}/" class="car-link">
                        <div class="car-image-wrapper">
                            <img src="${car.image}">
                            <span class="badge">${car.year}</span>
                        </div>

                        <div class="car-body">

                            <h3 class="car-title">
                                ${car.brand} ${car.model}
                            </h3>

                            <div class="car-owner">
                                <i data-lucide="user"></i>
                                <span>${car.seller_name} ${car.seller_surname}</span>
                            </div>

                            <p class="price">${car.price}$</p>

                            <div class="car-specs">
                                <div class="spec">
                                    <i data-lucide="settings"></i>
                                    <span>${car.transmission}</span>
                                </div>

                                <div class="spec">
                                    <i data-lucide="gauge"></i>
                                    <span>${car.mileage ?? "—"} км</span>
                                </div>

                                <div class="spec">
                                    <i data-lucide="fuel"></i>
                                    <span>${car.fuel}</span>
                                </div>

                                <div class="spec">
                                    <i data-lucide="map-pin"></i>
                                    <span>${car.region}</span>
                                </div>
                            </div>

                        </div>
                    </a>
                `;

                grid.appendChild(div);
            });

            lucide.createIcons();

            offsetCar += data.cars.length;

            moreCarButton.style.display =
                data.cars.length < loadCarCount ||
                (data.cars.length === 0 && offsetCar === 0) ? "none" : "block";
        });
}

moreCarButton.addEventListener("click", () => loadMoreCars(false));


document.querySelector(".filter-form")?.addEventListener("submit", (e) => {
    e.preventDefault();
    loadMoreCars(true);
});


document.addEventListener("DOMContentLoaded", () => {
    loadMoreCars(true);
});


initDeleteModal((id) => {
    fetch(`${endpoints[USER_MODE].delete(id, next)}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".car-card")
            ?.remove();
    });
});