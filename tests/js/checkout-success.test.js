/**
 * @jest-environment jsdom
 */

/**
 * Tests for automatic payment confirmation retries.
 */

describe("Checkout Payment Confirmation", () => {
    beforeEach(() => {
        jest.resetModules();
        jest.useFakeTimers();
        jest.spyOn(global, "setTimeout");

        sessionStorage.clear();

        window.history.replaceState(
            {},
            "",
            "/checkout/success/?session_id=cs_test_001"
        );
    });

    afterEach(() => {
        jest.clearAllTimers();
        jest.restoreAllMocks();
        jest.useRealTimers();
        sessionStorage.clear();
    });

    test("Pending payment schedules a refresh after three seconds", () => {
        require("../../static/js/checkout-success.js");

        expect(setTimeout).toHaveBeenCalledWith(
            expect.any(Function),
            3000
        );

        expect(
            sessionStorage.getItem("checkoutRefreshCount_cs_test_001")
        ).toBe("1");
    });

    test("Refresh attempts stop after five retries", () => {
        sessionStorage.setItem(
            "checkoutRefreshCount_cs_test_001",
            "5"
        );

        require("../../static/js/checkout-success.js");

        expect(setTimeout).not.toHaveBeenCalled();

        expect(
            sessionStorage.getItem("checkoutRefreshCount_cs_test_001")
        ).toBe("5");
    });

    test("Each checkout session uses a separate refresh counter", () => {
        sessionStorage.setItem(
            "checkoutRefreshCount_cs_test_001",
            "5"
        );

        window.history.replaceState(
            {},
            "",
            "/checkout/success/?session_id=cs_test_002"
        );

        require("../../static/js/checkout-success.js");

        expect(
            sessionStorage.getItem("checkoutRefreshCount_cs_test_001")
        ).toBe("5");

        expect(
            sessionStorage.getItem("checkoutRefreshCount_cs_test_002")
        ).toBe("1");

        expect(setTimeout).toHaveBeenCalledWith(
            expect.any(Function),
            3000
        );
    });
});