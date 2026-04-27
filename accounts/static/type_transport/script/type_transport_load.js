const moreTypeTransportsButton = document.querySelector(".load-more-type_transports");
const loadTypeTransportCount = parseInt(moreTypeTransportsButton.dataset.loadCount);
const emptyTypeTransportState = document.getElementById("empty-type_transport-state");
const typeTransportSearchInput = document.getElementById("type_transport-search-input");
let offsetTypeTransport = 0;
const next = encodeURIComponent(window.location.href);

function loadMoreTypeTransports() {
    const params = new URLSearchParams({
        offset: offsetTypeTransport,
        load: loadTypeTransportCount + 1,
        type_transport_search: typeTransportSearchInput?.value || ""
    });
    fetch(`/account/admin/type_transports/load-more/?${params.toString()}`)
        .then(response => response.json())
        .then(data => {
            const grid = document.getElementById("type_transport-grid");
            const type_transportsToRender = data.type_transports.slice(0, loadTypeTransportCount);


            if (offsetTypeTransport === 0) {
                grid.innerHTML = "";
            }
            if (data.type_transports.length === 0 && offsetTypeTransport === 0) {
                emptyTypeTransportState.style.display = "block";
                moreTypeTransportsButton.style.display = "none";
                return;
            } else {
                emptyTypeTransportState.style.display = "none";
            }


            type_transportsToRender.forEach(type => {
                const div = document.createElement("div");
                div.className = "type_transport-card";

                div.innerHTML = `
                    <a href="/account/admin/type_transports/${type.id}/edit/?next=${next}" class="edit-btn">
                        ✏️
                    </a>
                    <a href="#" class="delete-btn" data-id="${type.id}">
                        🗑️
                    </a>

                    <p>${type.name}</p>
                    <span class="type_transport-count">${type.car_count} авто</span>
                `;

                grid.appendChild(div);
            });

            offsetTypeTransport += type_transportsToRender.length;

            if (data.type_transports.length <= loadTypeTransportCount ||
                (data.type_transports.length === 0 && offsetTypeTransport === 0)) {
                moreTypeTransportsButton.style.display = "none";
            }
            else{
                moreTypeTransportsButton.style.display = "block";
            }
        });
}

document.addEventListener("DOMContentLoaded", () => {
    loadMoreTypeTransports();
});


let searchTimeout;
typeTransportSearchInput.addEventListener("input", () => {
    clearTimeout(searchTimeout);

    searchTimeout = setTimeout(() => {
        offsetTypeTransport = 0;
        loadMoreTypeTransports();
    }, 300);
});

initDeleteModal((id) => {
    fetch(`/account/admin/type_transports/${id}/delete/?next=${next}`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        }
    }).then(() => {
        document.querySelector(`[data-id="${id}"]`)
            ?.closest(".type_transport-card")
            ?.remove();
    });
});