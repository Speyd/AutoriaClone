const moreRegionsButton = document.querySelector(".load-more-regions");
const loadRegionCount = parseInt(moreRegionsButton.dataset.loadCount);
const emptyRegionState = document.getElementById("empty-region-state");
const regionSearchInput = document.getElementById("region-search-input");
let offsetRegion = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreRegions() {
    const params = new URLSearchParams({
        offset: offsetRegion,
        load: loadRegionCount + 1,
        region_search: regionSearchInput?.value || ""
    });
    fetch(`/account/admin/regions/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("region-grid");
            const regionsToRender = data.regions.slice(0, loadRegionCount);


            if (offsetRegion === 0) {
                grid.innerHTML = "";
            }
            if (data.regions.length === 0 && offsetRegion === 0) {
                emptyRegionState.style.display = "block";
                moreRegionsButton.style.display = "none";
                return;
            } else {
                emptyRegionState.style.display = "none";
            }


            regionsToRender.forEach(region => {
                const div = document.createElement("div");
                div.className = "region-card";

                div.innerHTML = `
                    <a href="/account/admin/regions/${region.id}/edit/?next=${next}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${region.id}">
                        🗑️
                    </a>

                    <p>${region.name}</p>
                    <span class="region-count">${region.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetRegion += regionsToRender.length;

            if (data.regions.length <= loadRegionCount ||
                (data.regions.length === 0 && offsetRegion === 0)) {
                moreRegionsButton.style.display = "none";
            }
            else{
                moreRegionsButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreRegions();
});


let searchTimeout;
regionSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetRegion = 0;
        loadMoreRegions();
    }, 300);
});

initDeleteModal((id) => {
    fetch(`/account/admin/regions/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".region-card")
            ?.remove();
    });
});