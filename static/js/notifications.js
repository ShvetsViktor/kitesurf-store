/**
 * Display Bootstrap Toast notifications for server-side messages
 * and asynchronous application actions.
 */

function initialiseToast(toastElement) {
    const level = toastElement.dataset.messageLevel;

    const variants = {
        success: "success",
        info: "info",
        warning: "warning",
        error: "danger",
        danger: "danger",
    };

    const titles = {
        success: "Success",
        info: "Information",
        warning: "Warning",
        error: "Unable to complete action",
        danger: "Unable to complete action",
    };

    const variant = variants[level] || "secondary";
    const persistent = ["warning", "error", "danger"].includes(level);
    const hasAction = Boolean(toastElement.querySelector(".toast-action"));

    toastElement.classList.add(
        `bg-${variant}-subtle`,
        `text-${variant}-emphasis`,
        `border-${variant}-subtle`
    );

    const header = toastElement.querySelector(".toast-header");
    const title = header.querySelector("strong");

    if (!title.textContent.trim()) {
        title.textContent = titles[level] || "Notification";
    }

    header.classList.add(
        `bg-${variant}-subtle`,
        `text-${variant}-emphasis`
    );

    const toast = bootstrap.Toast.getOrCreateInstance(toastElement, {
        autohide: !persistent,
        delay: hasAction ? 8000 : 5000,
    });

    toastElement.addEventListener(
        "hidden.bs.toast",
        () => {
            toast.dispose();
            toastElement.remove();
        },
        { once: true }
    );

    toast.show();
}

/**
 * Create and display a notification for an asynchronous action.
 */
function showNotification(message, level = "info", showBagLink = false) {
    const container = document.querySelector("#site-feedback");

    if (!container) return;

    // Replace previous asynchronous notifications of the same level.
    container.querySelectorAll(".toast[data-dynamic='true']").forEach(
        existingToast => {
            if (existingToast.dataset.messageLevel === level) {
                bootstrap.Toast.getInstance(existingToast)?.dispose();
                existingToast.remove();
            }
        }
    );

    const toastElement = document.createElement("div");

    toastElement.className = "toast";
    toastElement.dataset.messageLevel = level;
    toastElement.dataset.dynamic = "true";
    toastElement.setAttribute("role", "status");
    toastElement.setAttribute("aria-atomic", "true");

    toastElement.innerHTML = `
        <div class="toast-header">
            <strong class="me-auto"></strong>
            <button
                type="button"
                class="btn-close"
                data-bs-dismiss="toast"
                aria-label="Close notification"
            ></button>
        </div>
        <div class="toast-body"></div>
    `;

    const body = toastElement.querySelector(".toast-body");

    body.textContent = message;

    if (showBagLink && container.dataset.bagUrl) {
        toastElement.querySelector(".toast-header strong").textContent =
            "Added to your bag";

        const link = document.createElement("a");

        link.href = container.dataset.bagUrl;
        link.className = "toast-action d-block mt-2 fw-semibold";
        link.textContent = "View Shopping Bag →";

        body.appendChild(link);
    }

    container.appendChild(toastElement);

    initialiseToast(toastElement);
}

/**
 * Display messages supplied by Django when the page loads.
 */
document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("#site-feedback .toast").forEach(
        initialiseToast
    );
});