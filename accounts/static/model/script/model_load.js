const moreModelsButton = document.querySelector(".load-more-models");
const loadModelCount = parseInt(moreModelsButton.dataset.loadCount);
const emptyModelState = document.getElementById("empty-model-state");
const modelSearchInput = document.getElementById("model-search-input");
const brandSelect = document.querySelector('select[name="brand"]');

let offsetModel = 0;
const next = encodeURIComponent(window.location.href);
let searchTimeout = null;

function loadMoreModels(reset = false) {

    if (reset) {
        offsetModel = 0;
    }

    const params = new URLSearchParams({
        offset: offsetModel,
        load: loadModelCount + 1,
        model_search: modelSearchInput?.value || "",
        brand_id: brandSelect?.value || ""
    });

    fetch(`/account/admin/models/load-more/?${params.toString()}`)
        .then(res => res.json())
        .then(data => {
            const grid = document.getElementById("model-grid");
            const modelsToRender = data.models.slice(0, loadModelCount);

            if (reset) {
                grid.innerHTML = "";
            }

            if (data.models.length === 0 && offsetModel === 0) {
                emptyModelState.style.display = "block";
                moreModelsButton.style.display = "none";
                return;
            } else {
                emptyModelState.style.display = "none";
            }

            modelsToRender.forEach(model => {
                const div = document.createElement("div");
                div.className = "model-card";

                div.innerHTML = `
                    <a href="/account/admin/models/${model.id}/edit/?next=${next}" class="edit-btn">✏️</a>
                    <a href="#" class="delete-btn" data-id="${model.id}">🗑️</a>

                    <p>${model.name}</p>
                    <span class="model-brand">${model.brand}</span>
                    <span class="model-count">${model.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetModel += modelsToRender.length;

            if (data.models.length <= loadModelCount) {
                moreModelsButton.style.display = "none";
            } else {
                moreModelsButton.style.display = "block";
            }
        });
}



document.addEventListener("DOMContentLoaded", () => {
    loadMoreModels();
});


modelSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        loadMoreModels(true);
    }, 300);
});


brandSelect.addEventListener("change", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        loadMoreModels(true);
    }, 300);
});

moreModelsButton.addEventListener("click", () => {
    loadMoreModels(false);
});

initDeleteModal((id) => {
    fetch(`/account/admin/models/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".model-card")
            ?.remove();
    });
});