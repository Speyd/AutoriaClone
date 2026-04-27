function toggleContacts(btn) {
    const block = document.getElementById("contact-info");

    if (block.style.display === "none" || block.style.display === "") {
        block.style.display = "block";
        btn.innerText = "Скрыть контакты";
    } else {
        block.style.display = "none";
        btn.innerText = "Показать контакты";
    }
}