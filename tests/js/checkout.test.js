/**
 * @jest-environment jsdom
 */

/**
 * Tests for checkout address selection and form submission.
 */

describe("Checkout Address Selection", () => {
    const address = {
        full_name: "John Smith",
        address_line_1: "20 Market Street",
        address_line_2: "Flat 2",
        city: "Chorley",
        county: "Lancashire",
        postcode: "PR7 1AA",
        phone_number: "07123456789",
    };

    beforeEach(() => {
        jest.resetModules();

        document.body.innerHTML = `
            <form id="saved-address-form" method="get">
                <select id="saved-address" name="address">
                    <option value="">Select a saved address</option>
                    <option value="1">Saved address</option>
                </select>

                <button id="use-address-button" type="submit">
                    Use Address
                </button>
            </form>

            <script id="saved-addresses-data" type="application/json">
                ${JSON.stringify({"1": address})}
            </script>

            <div id="address-feedback" role="status"></div>

            <form id="checkout-form" method="post">
                <input name="full_name">
                <input name="address_line_1">
                <input name="address_line_2">
                <input name="city">
                <input name="county">
                <input name="postcode">
                <input name="phone_number">
                <input name="email" value="custom@example.com">
            </form>
        `;
    });

    function selectAddress() {
        require("../../static/js/checkout.js");

        document.dispatchEvent(
            new Event("DOMContentLoaded")
        );

        const select = document.querySelector("#saved-address");

        select.value = "1";

        select.dispatchEvent(
            new Event("change", { bubbles: true })
        );
    }

    test("Selecting an address populates all delivery fields", () => {
        selectAddress();

        Object.entries(address).forEach(([field, value]) => {
            expect(
                document.querySelector(
                    `#checkout-form [name="${field}"]`
                ).value
            ).toBe(value);
        });
    });

    test("Selecting an address preserves the entered email", () => {
        selectAddress();

        expect(
            document.querySelector(
                '#checkout-form [name="address_line_1"]'
            ).value
        ).toBe(address.address_line_1);

        expect(
            document.querySelector(
                '#checkout-form [name="email"]'
            ).value
        ).toBe("custom@example.com");
    });
});

describe("Checkout Form Submission", () => {
    beforeEach(() => {
        jest.resetModules();

        document.body.innerHTML = `
            <form id="checkout-form" method="post">
                <input name="email" value="customer@example.com">

                <button type="submit">
                    Continue to Payment
                </button>
            </form>
        `;
    });

    test("Checkout prevents repeated form submission", () => {
        require("../../static/js/checkout.js");

        document.dispatchEvent(
            new Event("DOMContentLoaded")
        );

        const form = document.querySelector("#checkout-form");
        const button = form.querySelector('button[type="submit"]');

        const firstSubmission = new Event("submit", {
            bubbles: true,
            cancelable: true,
        });

        form.dispatchEvent(firstSubmission);

        expect(firstSubmission.defaultPrevented).toBe(false);
        expect(button.disabled).toBe(true);
        expect(button.textContent).toBe("Processing...");

        const secondSubmission = new Event("submit", {
            bubbles: true,
            cancelable: true,
        });

        form.dispatchEvent(secondSubmission);

        expect(secondSubmission.defaultPrevented).toBe(true);
    });
});