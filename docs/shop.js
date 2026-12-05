// Hardcover direct-order availability and Stripe Payment Link.
// To open orders, paste the https://buy.stripe.com/... URL
// and set inStock to true.
const SHOP_CATALOG = {
  "polite-confessions": {
    inStock: false,
    paymentLink: "https://buy.stripe.com/28EeVe5Zw9Ka94M7l6bV603",
    cta: "Buy Hardcover — $28",
  },
};

function applyShopState(catalog) {
  let anyInStock = false;

  document.querySelectorAll("[data-sku]").forEach((card) => {
    const sku = card.getAttribute("data-sku");
    const item = catalog[sku];
    if (!item || !item.inStock || !/^https:\/\//.test(item.paymentLink)) return;

    anyInStock = true;

    const pill = card.querySelector(".buy-status-pill");
    if (pill) {
      pill.textContent = "In Stock";
      pill.classList.add("is-in-stock");
    }

    const note = card.querySelector("[data-buy-status-note]");
    if (note) {
      note.textContent = "Ships in 3–5 business days";
    }

    const luluLead = card.querySelector("[data-buy-lulu-lead]");
    if (luluLead) {
      luluLead.textContent = "Prefer to print your own?";
    }

    const oldBtn = card.querySelector("[data-buy-cta]");
    if (oldBtn) {
      const link = document.createElement("a");
      link.className = "btn btn-primary buy-cta";
      link.href = item.paymentLink;
      link.rel = "noopener noreferrer";
      link.textContent = item.cta;
      oldBtn.replaceWith(link);
    }
  });

  if (anyInStock) {
    const lead = document.querySelector("[data-buy-status-copy]");
    if (lead) {
      lead.textContent = "In stock now—orders ship within 3–5 business days via tracked USPS Media Mail.";
    }
  }
}

applyShopState(SHOP_CATALOG);
