/**
 * Refresh the pending payment confirmation page.
 * Limit automatic refreshes to five attempts per checkout session.
 */
const checkoutSessionId = new URLSearchParams(
    window.location.search
).get("session_id");

const refreshKey = `checkoutRefreshCount_${checkoutSessionId}`;

const refreshCount = Number(
    sessionStorage.getItem(refreshKey) || 0
);

if (refreshCount < 5) {
    sessionStorage.setItem(
        refreshKey,
        refreshCount + 1
    );

    setTimeout(() => {
        window.location.reload();
    }, 3000);
}