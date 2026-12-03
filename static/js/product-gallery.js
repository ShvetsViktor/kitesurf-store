/**
 * Handles product image selection through gallery thumbnails.
 */

document.addEventListener("DOMContentLoaded", () => {
    const mainImage = document.querySelector("#product-main-image");
    const thumbnails = document.querySelectorAll(
        ".product-gallery-thumbnail"
    );

    if (!mainImage || !thumbnails.length) {
        return;
    }

    thumbnails.forEach(thumbnail => {
        thumbnail.addEventListener("click", () => {
            mainImage.src = thumbnail.dataset.imageUrl;

            thumbnails.forEach(item => {
                item.setAttribute(
                    "aria-pressed",
                    String(item === thumbnail)
                );
            });
        });
    });
});