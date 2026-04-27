document.addEventListener("DOMContentLoaded", function () {
    const isSold = document.querySelector('input[name="is_sold"]');
    const buyer = document.querySelector('input[name="buyer"]');
    const soldAt = document.querySelector('input[name="sold_at"]');

    function toggleRequired() {
        if (isSold.checked) {
            buyer.required = true;
            soldAt.required = true;
        } else {
            buyer.required = false;
            soldAt.required = false;
        }
    }

    isSold.addEventListener("change", toggleRequired);
    toggleRequired();
});