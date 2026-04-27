const moreTransmissionsButton = document.querySelector(".load-more-transmissions");
const loadTransmissionCount = parseInt(moreTransmissionsButton.dataset.loadCount);
const emptyTransmissionState = document.getElementById("empty-transmission-state");
const transmissionSearchInput = document.getElementById("transmission-search-input");
let offsetTransmission = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreTransmissions() {
    const params = new URLSearchParams({
        offset: offsetTransmission,
        load: loadTransmissionCount + 1,
        transmission_search: transmissionSearchInput?.value || ""
    });
    fetch(`/account/admin/transmissions/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("transmission-grid");
            const transmissionsToRender = data.transmissions.slice(0, loadTransmissionCount);


            if (offsetTransmission === 0) {
                grid.innerHTML = "";
            }
            if (data.transmissions.length === 0 && offsetTransmission === 0) {
                emptyTransmissionState.style.display = "block";
                moreTransmissionsButton.style.display = "none";
                return;
            } else {
                emptyTransmissionState.style.display = "none";
            }


            transmissionsToRender.forEach(transmission => {
                const div = document.createElement("div");
                div.className = "transmission-card";

                div.innerHTML = `
                    <a href="/account/admin/transmissions/${transmission.id}/edit/?next=${next}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${transmission.id}">
                        🗑️
                    </a>

                    <p>${transmission.name}</p>
                    <span class="transmission-count">${transmission.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetTransmission += transmissionsToRender.length;

            if (data.transmissions.length <= loadTransmissionCount ||
                (data.transmissions.length === 0 && offsetTransmission === 0)) {
                moreTransmissionsButton.style.display = "none";
            }
            else{
                 moreTransmissionsButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreTransmissions();
});


let searchTimeout;
transmissionSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetTransmission = 0;
        loadMoreTransmissions();
    }, 300);
});

initDeleteModal((id) => {
    fetch(`/account/admin/transmissions/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".transmission-card")
            ?.remove();
    });
});