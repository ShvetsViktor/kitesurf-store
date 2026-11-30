/**
 * Populate checkout delivery fields from saved customer addresses.
 */

document.addEventListener("DOMContentLoaded", () => {
    const addressForm = document.querySelector("#saved-address-form");
    const addressSelect = document.querySelector("#saved-address");
    const addressData = document.querySelector("#saved-addresses-data");
    const checkoutForm = document.querySelector("#checkout-form");
    const useAddressButton = document.querySelector("#use-address-button");
    const feedback = document.querySelector("#address-feedback");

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