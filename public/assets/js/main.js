const logoSource = new URL("../images/Logo.png", document.currentScript.src)
  .href;
for (const brand of document.querySelectorAll(".brand")) {
  if (brand.querySelector(".brand-logo")) continue;
  const logo = document.createElement("img");
  logo.className = "brand-logo";
  logo.src = logoSource;
  logo.alt = "";
  brand.prepend(logo);
}

for (const navigation of document.querySelectorAll(
  ".navigation, .mobile-navigation nav",
)) {
  const links = [...navigation.querySelectorAll("a")];
  if (links.some((link) => link.hash === "#reviews")) continue;
  const homeLink = links.find(
    (link) => link.textContent.trim().toLowerCase() === "home",
  );
  if (!homeLink) continue;
  const reviewsLink = document.createElement("a");
  const reviewsUrl = new URL(homeLink.href);
  reviewsUrl.hash = "reviews";
  reviewsLink.href = reviewsUrl.href;
  reviewsLink.textContent = "Reviews";
  const destinationsLink = links.find(
    (link) => link.textContent.trim().toLowerCase() === "destinations",
  );
  if (destinationsLink) destinationsLink.after(reviewsLink);
  else navigation.append(reviewsLink);
}

if (!document.querySelector(".whatsapp-float")) {
  const whatsappLink = document.createElement("a");
  whatsappLink.className = "whatsapp-float";
  whatsappLink.href = "https://wa.me/94764743798";
  whatsappLink.target = "_blank";
  whatsappLink.rel = "noopener noreferrer";
  whatsappLink.setAttribute(
    "aria-label",
    "Chat with Serenda Travels on WhatsApp",
  );
  whatsappLink.innerHTML = `
  <svg class="icon whatsapp-icon" viewBox="0 0 24 24"
       aria-hidden="true" fill="currentColor">
    <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.198.297-.767.966-.94 1.164-.173.198-.347.223-.644.074-.297-.149-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.52.149-.174.198-.298.297-.496.1-.198.05-.372-.025-.52-.074-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.67-.51l-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.095 3.2 5.077 4.487.709.306 1.262.489 1.694.626.712.227 1.36.195 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.999-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.987 2.898a9.825 9.825 0 012.893 6.994c-.002 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.143 1.588 5.946L.057 24l6.304-1.654a11.882 11.882 0 005.684 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.479-8.413z"/>
  </svg>
  <span>WhatsApp</span>
`;

  document.body.append(whatsappLink);
}

const menuButton = document.querySelector(".menu");
const mobileMenu = document.querySelector(".mobile-navigation");
if (menuButton && mobileMenu) {
  menuButton.addEventListener("click", () => {
    mobileMenu.showModal();
    menuButton.setAttribute("aria-expanded", "true");
    document.documentElement.classList.add("menu-open");
  });
  mobileMenu.addEventListener("close", () => {
    menuButton.setAttribute("aria-expanded", "false");
    document.documentElement.classList.remove("menu-open");
  });
  mobileMenu.addEventListener("click", (event) => {
    if (event.target.closest("a")) mobileMenu.close();
  });
  matchMedia("(min-width: 961px)").addEventListener("change", (event) => {
    if (event.matches && mobileMenu.open) mobileMenu.close();
  });
}

if (
  "IntersectionObserver" in window &&
  !matchMedia("(prefers-reduced-motion: reduce)").matches
) {
  const reveal = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add("revealing");
        reveal.unobserve(entry.target);
      }
    },
    { threshold: 0.18 },
  );
  document
    .querySelectorAll("[data-reveal]")
    .forEach((section) => reveal.observe(section));
}

const lightbox = document.querySelector(".lightbox");
if (lightbox) {
  const photo = lightbox.querySelector("img");
  const caption = lightbox.querySelector("p");
  document.querySelectorAll(".gallery-trigger").forEach((trigger) => {
    trigger.addEventListener("click", () => {
      const thumbnail = trigger.querySelector("img");
      photo.src = thumbnail.currentSrc;
      photo.alt = thumbnail.alt;
      caption.textContent = trigger.querySelector("span").textContent;
      lightbox.showModal();
    });
  });
  lightbox.addEventListener("click", (event) => {
    if (event.target === lightbox) lightbox.close();
  });
}
