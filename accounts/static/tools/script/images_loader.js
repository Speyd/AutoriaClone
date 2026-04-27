const dropImagesZone = document.getElementById('images-drop-zone');
const input = document.getElementById('images-input');
const previewImagesContainer = document.getElementById('images-preview-container');

document.querySelectorAll(".delete-existing").forEach(btn => {
    btn.addEventListener("click", function () {
        this.parentElement.remove();
    });
});
dropImagesZone.addEventListener('click', () => input.click());

dropImagesZone.addEventListener('dragover', e => e.preventDefault());

dropImagesZone.addEventListener('drop', e => {
    e.preventDefault();
    handleFiles(e.dataTransfer.files);
});

input.addEventListener('change', function () {
    handleFiles(this.files);
});

function handleFiles(files) {
    for (let file of files) {
        if (!file.type.startsWith("image/")) continue;

        const reader = new FileReader();

        reader.onload = function (e) {
            const wrapper = document.createElement("div");
            wrapper.classList.add("preview-item");

            wrapper.innerHTML = `
                <img src="${e.target.result}" />
                <button type="button">✕</button>
            `;

            wrapper.querySelector("button").onclick = () => wrapper.remove();

            previewImagesContainer.appendChild(wrapper);
        };

        reader.readAsDataURL(file);
    }
}