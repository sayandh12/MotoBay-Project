document.addEventListener("DOMContentLoaded", () => {
    const menuToggle = document.getElementById("menu-toggle");
    const navLinks = document.getElementById("nav-links");
    const authButtons = document.getElementById("auth-buttons");

    menuToggle.addEventListener("click", () => {
        navLinks.classList.toggle("active");
        authButtons.classList.toggle("active");
    });
});
