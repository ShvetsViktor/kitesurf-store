/**
 * Handle checkout submission and saved delivery address selection.
 */

document.addEventListener("DOMContentLoaded", () => {
    const addressForm = document.querySelector("#saved-address-form");
    const addressSelect = document.querySelector("#saved-address");
    const addressData = document.querySelector("#saved-addresses-data");
    const checkoutForm = document.querySelector("#checkout-form");
    const useAddressButton = document.querySelector("#use-address-button");
    const feedback = document.querySelector("#address-feedback");

    if (checkoutForm) {
        const paymentButton = Array.from(checkoutForm.elements).find(
            element => element.tagName === "BUTTON" &&
                element.type === "submit"
        );

        if (paymentButton) {
            const originalButtonText = paymentButton.textContent;
            let isSubmitting = false;

            checkoutForm.addEventListener("submit", event => {
                if (isSubmitting) {
                    event.preventDefault();
                    return;
                }

                isSubmitting = true;
                paymentButton.disabled = true;
                paymentButton.textContent = "Processing...";
            });

            window.addEventListener("pageshow", () => {
                isSubmitting = false;
                paymentButton.disabled = false;
                paymentButton.textContent = originalButtonText;
            });
        }
    }

    if (
        !addressForm ||
        !addressSelect ||
        !addressData ||
        !checkoutForm
    ) {
        return;
    }

    const addresses = JSON.parse(addressData.textContent);

    const deliveryFields = [
        "full_name",
        "address_line_1",
        "address_line_2",
        "city",
        "county",
        "postcode",
        "phone_number",
    ];

    function applyAddress() {
        const address = addresses[addressSelect.value];

        if (!address) {
            return;
        }

        deliveryFields.forEach(field => {
            const input = checkoutForm.elements.namedItem(field);

            if (input) {
                input.value = address[field] ?? "";
            }
        });

        if (feedback) {
            feedback.textContent = "Delivery address updated.";
        }
    }

    addressSelect.addEventListener("change", applyAddress);

    addressForm.addEventListener("submit", event => {
        event.preventDefault();
        applyAddress();
    });

    if (useAddressButton) {
        useAddressButton.hidden = true;
    }
});