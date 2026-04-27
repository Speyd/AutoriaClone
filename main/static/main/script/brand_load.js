const moreBrandButton = document.querySelector(".load-more-brands");
const loadBrandCount = parseInt(moreBrandButton.dataset.loadCount);
const emptyBrandState = document.getElementById("empty-brand-state");
let offsetBrand = 0;

function loadMoreBrands() {

    fetch(`/load-more-brands/?offset=${offsetBrand}&load=${loadBrandCount+1}`)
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
                    <img src="${brand.image}">
                    <p>${brand.name}</p>
                `;

                grid.appendChild(div);
            });

            offsetBrand += data.brands.length;

            if (data.brands.length <= loadBrandCount) {
                moreBrandButton.style.display = "none";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreBrands();
});