const inputCity = document.getElementById("city-search");
const dropdownCity = document.getElementById("city-dropdown");
const hiddenCity = document.getElementById("city-id");
const region = document.getElementById("region");

let timeoutCity = null;

inputCity.addEventListener("input", () => {
    clearTimeout(timeoutCity);

    timeoutCity = setTimeout(async () => {
        const q = inputCity.value;

        if (q.length < 2) 
        {
            dropdownCity.classList.add("hidden");
            return;
        }

        const res = await fetch(`/account/api/cities/?q=${q}`);
        const data = await res.json();

        dropdownCity.innerHTML = "";
        dropdownCity.classList.remove("hidden");

        data.forEach(city => {
            const div = document.createElement("div");
            div.className = "dropdown-item";
            div.innerText = city.name;

            div.onclick = () => {
                inputCity.value = city.name;
                hiddenCity.value = city.id;
                region.value = city.region;
                dropdownCity.classList.add("hidden");
            };

            dropdownCity.appendChild(div);
        });

    }, 200);
});