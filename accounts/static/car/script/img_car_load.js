document.getElementById("add-image-btn").addEventListener("click", function () {
    const container = document.getElementById("images-container");

    const div = document.createElement("div");
    div.className = "image-input";

    div.innerHTML = `
        <input type="text" name="images[]" placeholder="https://example.com/image.jpg">
    `;

    container.appendChild(div);
});