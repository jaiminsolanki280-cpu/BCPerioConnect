document.addEventListener("DOMContentLoaded", function () {

    // PAGE LOADER
    const loader = document.querySelector(".page-loader");

    if (loader) {
        window.addEventListener("load", function () {
            setTimeout(() => {
                loader.classList.add("loaded");
            }, 800);
        });
    }


    // NAVBAR SCROLL EFFECT
    const navbar = document.getElementById("navbar");

    if (navbar) {
        window.addEventListener("scroll", function () {
            if (window.scrollY > 50) {
                navbar.classList.add("scrolled");
            } else {
                navbar.classList.remove("scrolled");
            }
        });
    }


    // MOBILE MENU
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    if (menuToggle && navLinks) {

        menuToggle.addEventListener("click", function () {
            navLinks.classList.toggle("active");
        });

        document.querySelectorAll(".nav-link, .nav-actions a").forEach(link => {
            link.addEventListener("click", function () {
                navLinks.classList.remove("active");
            });
        });

    }


    // SCROLL REVEAL ANIMATION
    const revealElements = document.querySelectorAll(".reveal");

    if ("IntersectionObserver" in window) {

        const observer = new IntersectionObserver((entries) => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {
                    entry.target.classList.add("visible");
                    observer.unobserve(entry.target);
                }

            });

        }, {
            threshold: 0.12
        });

        revealElements.forEach(element => {
            observer.observe(element);
        });

    } else {
        revealElements.forEach(element => {
            element.classList.add("visible");
        });
    }


    // STAGGER TREATMENT CARDS
    document.querySelectorAll(".treatment-card").forEach((card, index) => {
        card.style.transitionDelay = `${index * 100}ms`;
    });


    // PASSWORD SHOW / HIDE
    document.querySelectorAll(".password-toggle").forEach(button => {

        button.addEventListener("click", function () {

            const wrapper = this.closest(".input-wrapper");
            const input = wrapper?.querySelector("input");

            if (!input) return;

            const isPassword = input.type === "password";

            input.type = isPassword ? "text" : "password";

            this.textContent = isPassword ? "Hide" : "Show";

            this.setAttribute(
                "aria-label",
                isPassword ? "Hide password" : "Show password"
            );

        });

    });

});