/**
 * Preserves category navigation when an image fails to load.
 */

document.addEventListener("DOMContentLoaded", () => {
    const images = document.querySelectorAll(".category-card-image");

    images.forEach(image => {
        const hideImage = () => {
            image.hidden = true;
        };

        image.addEventListener("error", hideImage);

        if (image.complete && image.naturalWidth === 0) {
            hideImage();
        }
    });
});