/**
 * Handle adding products to the shopping bag asynchronously.
 * Display success or error feedback without reloading the page.
 */
document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("#add-to-bag-form");
    const bagCount = document.querySelector("#bag-count");

    if (!form) return;

    form.addEventListener("submit", async (event) => {
        event.preventDefault();

        const button = form.querySelector('button[type="submit"]');
        const stock = Number(button.dataset.stock);
        const hadFocus = document.activeElement === button;

        button.disabled = true;

        try {
            const response = await fetch(form.action, {
                method: "POST",
                body: new FormData(form),
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(data.error || "Unable to add product.");
            }

            if (bagCount) {
                bagCount.textContent = data.bag_count;
            }

            if (data.quantity >= stock) {
                button.textContent = "Maximum Stock Reached";
            } else {
                button.disabled = false;
            }

            showNotification(
                "Product added successfully.",
                "success",
                true
            );

        } catch (error) {
            showNotification(error.message, "error");
            button.disabled = false;
        } finally {
            if (hadFocus && !button.disabled) {
                button.focus();
            }
        }
    });
});

/**
 * Handle shopping bag quantity updates asynchronously.
 * Refresh item subtotals, bag total and header count without reloading.
 */
document.addEventListener("DOMContentLoaded", () => {
    const updateForms = document.querySelectorAll(".bag-update-form");
    const bagTotal = document.querySelector("#bag-total");
    const bagCount = document.querySelector("#bag-count");

    updateForms.forEach((form) => {
        form.addEventListener("submit", async (event) => {
            event.preventDefault();

            const button = form.querySelector('button[type="submit"]');
            const subtotal = form.closest(".bag-item")
                .querySelector(".bag-item-subtotal");

            button.disabled = true;

            try {
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                });

                const data = await response.json();

                if (!response.ok || !data.success) {
                    throw new Error(data.error || "Unable to update quantity.");
                }

                subtotal.textContent = data.subtotal;
                bagTotal.textContent = data.total;

                if (bagCount) {
                    bagCount.textContent = data.bag_count;
                }

                showNotification(
                    "Shopping bag updated.",
                    "success"
                );

            } catch (error) {
                showNotification(error.message, "error");

            } finally {
                button.disabled = false;
            }
        });
    });
});

/**
 * Remove products from the shopping bag asynchronously.
 * Update the total, header count and empty bag state without reloading.
 */
document.addEventListener("DOMContentLoaded", () => {
    const removeForms = document.querySelectorAll(".bag-remove-form");
    const bagTotal = document.querySelector("#bag-total");
    const bagContent = document.querySelector("#bag-content");
    const bagCount = document.querySelector("#bag-count");
    const checkoutButton = document.querySelector("#proceed-to-checkout");

    if (!bagContent) return;

    removeForms.forEach((form) => {
        form.addEventListener("submit", async (event) => {
            event.preventDefault();

            const button = form.querySelector('button[type="submit"]');
            const bagItem = form.closest(".bag-item");

            button.disabled = true;

            try {
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                });

                const data = await response.json();

                if (!response.ok || !data.success) {
                    throw new Error(data.error || "Unable to remove product.");
                }

                bagItem.remove();

                if (bagCount) {
                    bagCount.textContent = data.bag_count;
                }

                if (bagContent.querySelectorAll(".bag-item").length === 0) {
                    bagContent.innerHTML = `
                        <div class="card bag-empty-state">
                            <div class="card-body text-center py-5">
                                <h2 class="h5 mb-3">Your shopping bag is empty.</h2>
                                <p class="text-muted mb-0">
                                    Explore our kitesurfing equipment
                                    and add something to your bag.
                                </p>
                            </div>
                        </div>
                    `;

                    if (checkoutButton) {
                        checkoutButton.remove();
                    }

                } else if (bagTotal) {
                    if (data.total === null) {
                        window.location.reload();
                        return;
                    }

                    bagTotal.textContent = data.total;
                }

                showNotification(
                    "Product removed from your bag.",
                    "success"
                );

            } catch (error) {
                showNotification(error.message, "error");

            } finally {
                button.disabled = false;
            }
        });
    });
});