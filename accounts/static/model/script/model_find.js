document.addEventListener("DOMContentLoaded", () => {

    const inputModel = document.getElementById("model-search");
    const dropdownModel = document.getElementById("model-dropdown");
    const hiddenModel = document.getElementById("model-id");
    const hiddenBrand = document.getElementById("brand-id");

    let timeout = null;

    async function loadModels(q = "") {

        const brandId = hiddenBrand.value;

        if (!brandId) {
            dropdownModel.classList.add("hidden");
            return;
        }

        const res = await fetch(`/account/api/models/?brand_id=${brandId}&q=${q}`);
        const data = await res.json();

        renderModels(data);
    }

    function renderModels(data) {

        dropdownModel.innerHTML = "";

        if (!data.length) {
            dropdownModel.classList.add("hidden");
            return;
        }

        data.forEach(model => {

            const div = document.createElement("div");
            div.className = "dropdown-item";
            div.textContent = `${model.brand} ${model.name}`;

            div.onclick = () => {

                if (model.brand_id && model.brand_id != hiddenBrand.value) {
                    return;
                }

                inputModel.value = `${model.brand} ${model.name}`;
                hiddenModel.value = model.id;

                dropdownModel.classList.add("hidden");
            };

            dropdownModel.appendChild(div);
        });

        dropdownModel.classList.remove("hidden");
    }

    document.addEventListener("brand:changed", () => {
        inputModel.value = "";
        hiddenModel.value = "";
        loadModels();
    });

    inputModel.addEventListener("focus", () => {
        loadModels();
    });

    inputModel.addEventListener("input", () => {

        clearTimeout(timeout);

        timeout = setTimeout(() => {
            loadModels(inputModel.value.trim());
        }, 200);
    });

});