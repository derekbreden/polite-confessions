// Generated from shop.json by craft-shop sync. Do not edit by hand.
// Edit shop.json and re-run `craft-shop sync shop.json` to flip stock or links.
// craft-shop-stamp: 4fac037d671c5e93
const SHOP_CONFIG = {
  "ctaClass": "btn btn-primary buy-cta",
  "statusPill": "In Stock",
  "statusCopy": "In stock now—orders ship within 3–5 business days via tracked USPS Media Mail.",
  "statusNote": "Ships in 3–5 business days",
  "luluLead": "Prefer to print your own?"
};

const SHOP_CATALOG = {
  "polite-confessions": {
    "inStock": false,
    "paymentLink": "https://buy.stripe.com/28EeVe5Zw9Ka94M7l6bV603",
    "cta": "Buy Hardcover — $28"
  }
};

function applyShopState(catalog, config) {
  const cfg = config || {};
  let anyInStock = false;
  const setText = (el, fallback) => {
    if (!el) return;
    const text = el.getAttribute("data-in-stock-text") || fallback;
    if (text) el.textContent = text;
  };

  document.querySelectorAll("[data-sku]").forEach((card) => {
    const item = catalog[card.getAttribute("data-sku")];
    if (!item || !item.inStock || !/^https:\/\//.test(item.paymentLink || "")) return;
    anyInStock = true;

    const pill = card.querySelector(".buy-status-pill");
    if (pill) {
      setText(pill, item.statusPill || cfg.statusPill || "In Stock");
      pill.classList.add("is-in-stock");
    }
    setText(card.querySelector("[data-buy-status-note]"), item.statusNote || cfg.statusNote || "Ships in 3–5 business days");
    setText(card.querySelector("[data-buy-lulu-lead]"), item.luluLead || cfg.luluLead || "Prefer to print your own?");

    const oldBtn = card.querySelector("[data-buy-cta]");
    if (oldBtn) {
      const link = document.createElement("a");
      link.className = oldBtn.getAttribute("data-buy-cta-class") || item.ctaClass || cfg.ctaClass || "btn btn-buy btn-full";
      link.href = item.paymentLink;
      link.rel = "noopener noreferrer";
      link.textContent = oldBtn.getAttribute("data-in-stock-text") || item.cta;
      oldBtn.replaceWith(link);
    }
  });

  if (anyInStock) {
    document.querySelectorAll("[data-buy-status-copy]").forEach((el) => setText(el, cfg.statusCopy));
    document.querySelectorAll("[data-buy-footnote-lead]").forEach((el) => setText(el, cfg.footnoteLead || "In stock now"));
  }
}

applyShopState(SHOP_CATALOG, typeof SHOP_CONFIG !== "undefined" ? SHOP_CONFIG : {});
