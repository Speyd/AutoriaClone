const moreCarButton = document.querySelector(".load-more-cars");
const loadCarCount = parseInt(moreCarButton.dataset.loadCount);
const emptyCarState = document.getElementById("empty-car-state");
let offsetCar = 0;

const brandSelect = document.getElementById("filter-brand");
const typeSelect = document.getElementById("filter-type");
const fuelSelect = document.getElementById("filter-fuel");
const transmissionSelect = document.getElementById("filter-transmission");
const regionSelect = document.getElementById("filter-region");

const sortSelect = document.getElementById("sort-cars");
const yearMinInput = document.querySelector('input[name="year_min"]');
const yearMaxInput = document.querySelector('input[name="year_max"]');
const priceMinInput = document.querySelector('input[name="price_min"]');
const priceMaxInput = document.querySelector('input[name="price_max"]');





function loadMoreCars() {
    const params = new URLSearchParams({
        offset: offsetCar,
        load: loadCarCount,
        sort: sortSelect.value,
        brand: brandSelect.value,
        type_transport: typeSelect.value,
        fuel: fuelSelect.value,
        transmission: transmissionSelect.value,
        year_min: yearMinInput?.value || "",
        year_max: yearMaxInput?.value || "",
        price_min: priceMinInput?.value || "",
        price_max: priceMaxInput?.value || "",
        region: regionSelect?.value || "",

    });

    fetch(`/load-more-cars/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const list = document.getElementById("car-list");

            if (offsetCar === 0) {
                list.innerHTML = "";
            }
            if (data.cars.length === 0 && offsetCar === 0) {
                emptyCarState.style.display = "block";
                moreCarButton.style.display = "none";
                return;
            } else {
                emptyCarState.style.display = "none";
            }


            const carsToShow = data.cars.slice(0, loadCarCount);

            carsToShow.forEach(car => {
                const div = document.createElement("div");
                div.className = "car";

                div.innerHTML = `
                   <button class="fav-btn ${car.is_favorite ? 'active' : ''}" data-id="${car.id}">
                        <i data-lucide="heart"></i>
                    </button>

                    <a href="/car/${car.id}/">
                        <img src="${car.image}">
                        <h3>${car.brand} ${car.model} ${car.year}</h3>
                        <p class="price">${car.price}$</p>
                        <div class="car-specs">
                            <div class="spec"><i data-lucide="settings" class="icon"></i><span>${car.transmission}</span></div>
                            <div class="spec"><i data-lucide="gauge" class="icon"></i><span>${car.mileage ?? "—"} км</span></div>
                            <div class="spec"><i data-lucide="fuel" class="icon"></i><span>${car.fuel}</span></div>
                            <div class="spec"><i data-lucide="map-pin" class="icon"></i><span>${car.city}</span></div>
                        </div>
                    </a>
                `;
                list.appendChild(div);
            });

            lucide.createIcons();
            offsetCar += data.cars.length;

            if (data.cars.length < loadCarCount) {
                moreCarButton.style.display = "none";
            } else {
                moreCarButton.style.display = "block";
            }
        });
}




moreCarButton.addEventListener("click", loadMoreCars);

document.querySelector(".search-btn").addEventListener("click", () => {
    offsetCar = 0;
    loadMoreCars();
});

document.addEventListener("DOMContentLoaded", () => {
    loadMoreCars();
});



function applyRange(btn) {
    const container = btn.closest('.range-selector');
    const min = container.querySelector('input[name$="_min"]').value;
    const max = container.querySelector('input[name$="_max"]').value;
    const display = container.querySelector('.range-display');

    if(min && max){
        display.textContent = `${min} - ${max}`;
    } else if(min){
        display.textContent = `От ${min}`;
    } else if(max){
        display.textContent = `До ${max}`;
    } else {
        display.textContent = 'Выбрать';
    }

    container.classList.remove('open');
}
document.querySelectorAll('.range-inputs').forEach(inputs => {
  inputs.addEventListener('click', function(e) {
    e.stopPropagation();
  });
});

document.addEventListener("click", function (e) {
    const btn = e.target.closest(".fav-btn");
    if (!btn) return;

    const carId = btn.dataset.id;

    fetch(`/account/profile/favorite_cars/${carId}/toggle/`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    })
    .then(res => res.json())
    .then(data => {
        if (data.status === "added") {
            btn.classList.add("active");
        } else {
            btn.classList.remove("active");
        }
    });
});