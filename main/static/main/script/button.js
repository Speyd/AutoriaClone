document.querySelectorAll(".tabs button, .transport-tabs button").forEach(tab => {
    tab.addEventListener("click", () => {
        const parent = tab.parentElement;
        parent.querySelectorAll("button").forEach(btn => btn.classList.remove("active"));
        tab.classList.add("active");
    });
});