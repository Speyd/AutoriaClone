document.addEventListener("DOMContentLoaded", function() {
    const mainImage = document.getElementById("main-image");
    const thumbs = document.querySelectorAll(".gallery-thumbs .thumb");
    const leftArrow = document.getElementById("prev-image");
    const rightArrow = document.getElementById("next-image");

    const thumbsWrapper = document.querySelector(".gallery-thumbs");
    const leftThumbs = document.getElementById("thumbs-left");
    const rightThumbs = document.getElementById("thumbs-right");
    const scrollAmount = 150;

    function getCurrentIndex() {
        return Array.from(thumbs).findIndex(t => t.classList.contains("active"));
    }


    function scrollThumbsToCenter(index) {
        const thumb = thumbs[index];
        const wrapper = thumbsWrapper;

        const wrapperRect = wrapper.getBoundingClientRect();
        const thumbRect = thumb.getBoundingClientRect();

        const offset = thumbRect.left - wrapperRect.left + (thumbRect.width / 2) - (wrapperRect.width / 2);

        wrapper.scrollBy({ left: offset, behavior: 'smooth' });
    }

    function showImage(index) {
        if (index < 0) index = thumbs.length - 1;
        if (index >= thumbs.length) index = 0;

        mainImage.src = thumbs[index].src;
        thumbs.forEach(t => t.classList.remove("active"));
        thumbs[index].classList.add("active");

        scrollThumbsToCenter(index);
    }


    thumbs.forEach((thumb, index) => {
        thumb.addEventListener("click", (e) => {
            e.preventDefault(); 
            showImage(index);
        });
    });


    leftArrow.addEventListener("click", (e) => {
        e.preventDefault();
        let currentIndex = getCurrentIndex();
        showImage(currentIndex - 1);
    });

    rightArrow.addEventListener("click", (e) => {
        e.preventDefault();
        let currentIndex = getCurrentIndex();
        showImage(currentIndex + 1);
    });


    leftThumbs.addEventListener("click", (e) => {
        e.preventDefault();
        thumbsWrapper.scrollBy({ left: -scrollAmount, behavior: 'smooth' });
    });

    rightThumbs.addEventListener("click", (e) => {
        e.preventDefault();
        thumbsWrapper.scrollBy({ left: scrollAmount, behavior: 'smooth' });
    });


    showImage(0);
});