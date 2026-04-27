function getCookie(name) {
    let cookieValue = null;

    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');

        for (let cookie of cookies) {
            cookie = cookie.trim();

            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }

    return cookieValue;
}


function initDeleteModal(onConfirm) {
    const modal = document.getElementById("delete-modal");
    const cancelBtn = document.getElementById("cancel-delete");
    const confirmBtn = document.getElementById("confirm-delete");

    let deleteId = null;

    document.addEventListener("click", (e) => {
        const btn = e.target.closest(".delete-btn");
        if (!btn) return;

        e.preventDefault();
        deleteId = btn.dataset.id;

        modal?.classList.remove("hidden");
    });

    cancelBtn?.addEventListener("click", () => {
        modal?.classList.add("hidden");
        deleteId = null;
    });

    confirmBtn?.addEventListener("click", () => {
        if (!deleteId) return;

        onConfirm(deleteId);

        modal?.classList.add("hidden");
        deleteId = null;
    });
}