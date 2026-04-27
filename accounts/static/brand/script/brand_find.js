document.addEventListener("DOMContentLoaded", () => {

    const inputBrand = document.getElementById("brand-search");
    const dropdownBrand = document.getElementById("brand-dropdown");
    const hiddenBrand = document.getElementById("brand-id");

    const inputModel = document.getElementById("model-search");
    const hiddenModel = document.getElementById("model-id");

    let timeout = null;

    function renderBrands(data) {

        dropdownBrand.innerHTML = "";

        if (!data.length) {
            dropdownBrand.classList.add("hidden");
            return;
        }

        data.forEach(brand => {

            const div = document.createElement("div");
            div.className = "dropdown-item";
            div.textContent = brand.name;

            div.onclick = () => {

                inputBrand.value = brand.name;
                hiddenBrand.value = brand.id;

                inputModel.value = "";
                hiddenModel.value = "";

                dropdownBrand.classList.add("hidden");
            };

            dropdownBrand.appendChild(div);
        });

        dropdownBrand.classList.remove("hidden");
    }

    inputBrand.addEventListener("input", () => {

        clearTimeout(timeout);

        timeout = setTimeout(async () => {

            const q = inputBrand.value.trim();

            if (q.length < 2) {
                dropdownBrand.classList.add("hidden");
                return;
            }

            const res = await fetch(`/account/api/brands/?q=${q}`);
            const data = await res.json();

            renderBrands(data);

        }, 200);
    });

});