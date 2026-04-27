const moreBrandButton = document.querySelector(".load-more-brands");
const loadBrandCount = parseInt(moreBrandButton.dataset.loadCount);
const emptyBrandState = document.getElementById("empty-brand-state");
const brandSearchInput = document.getElementById("brand-search-input");
let offsetBrand = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreBrands() {
    const params = new URLSearchParams({
        offset: offsetBrand,
        load: loadBrandCount + 1,
        brand_search: brandSearchInput?.value || ""
    });
    fetch(`/account/admin/brands/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("brand-grid");
            const brandsToRender = data.brands.slice(0, loadBrandCount);


            if (offsetBrand === 0) {
                grid.innerHTML = "";
            }
            if (data.brands.length === 0 && offsetBrand === 0) {
                emptyBrandState.style.display = "block";
                moreBrandButton.style.display = "none";
                return;
            } else {
                emptyBrandState.style.display = "none";
            }


            brandsToRender.forEach(brand => {
                const div = document.createElement("div");
                div.className = "brand-card";

                div.innerHTML = `
                    <a href="/account/admin/brands/${brand.id}/edit/?next=${next}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${brand.id}">
                        🗑️
                    </a>

                    <img src="${brand.image}">
                    <p>${brand.name}</p>
                    <span class="brand-count">${brand.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetBrand += data.brands.length;

            if (data.brands.length <= loadBrandCount) {
                moreBrandButton.style.display = "none";
            }
            else{
                 moreBrandButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreBrands();
});


let searchTimeout;
brandSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetBrand = 0;
        loadMoreBrands();
    }, 300);
});

initDeleteModal((id) => {
    fetch(`/account/admin/brands/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".brand-card")
            ?.remove();
    });
});