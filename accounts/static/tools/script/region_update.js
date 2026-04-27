document.addEventListener("DOMContentLoaded", function () {
    const city = document.getElementById("city");

    if (!city) return;

    city.addEventListener("change", function () {
        const option = this.options[this.selectedIndex];
        const region = option.getAttribute("data-region");

        document.getElementById("region").value = region || "";
    });
});