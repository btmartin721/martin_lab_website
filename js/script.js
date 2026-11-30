// Martin Lab site scripts: mobile menu, light/dark toggle, list search, contact form.

(function () {
    // Apply a saved theme choice as early as possible.
    try {
        const saved = localStorage.getItem("theme");
        if (saved === "light" || saved === "dark") {
            document.documentElement.setAttribute("data-theme", saved);
        }
    } catch (e) { /* storage unavailable: follow the system setting */ }
})();

document.addEventListener("DOMContentLoaded", function () {
    // ---------- Mobile menu ----------
    const toggle = document.querySelector(".menu-toggle");
    const nav = document.getElementById("site-nav");
    if (toggle && nav) {
        toggle.addEventListener("click", function () {
            const open = nav.classList.toggle("open");
            toggle.setAttribute("aria-expanded", open ? "true" : "false");
        });
    }

    // ---------- Light / dark toggle ----------
    const themeBtn = document.querySelector(".theme-toggle");
    if (themeBtn) {
        const root = document.documentElement;
        const isDark = () => {
            const t = root.getAttribute("data-theme");
            if (t) return t === "dark";
            return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
        };
        const label = () => { themeBtn.textContent = isDark() ? "☀ Light mode" : "☾ Dark mode"; };
        label();
        themeBtn.addEventListener("click", function () {
            const next = isDark() ? "light" : "dark";
            root.setAttribute("data-theme", next);
            try { localStorage.setItem("theme", next); } catch (e) { /* ignore */ }
            label();
        });
    }

    // ---------- Search (publications & presentations) ----------
    const search = document.getElementById("searchBar");
    if (search) {
        const items = document.querySelectorAll("[data-searchable] li");
        const heads = document.querySelectorAll("[data-searchable] .year-head");
        const empty = document.querySelector(".empty-msg");
        search.addEventListener("input", function () {
            const q = search.value.trim().toLowerCase();
            let shown = 0;
            items.forEach(li => {
                const hit = li.textContent.toLowerCase().includes(q);
                li.style.display = hit ? "" : "none";
                if (hit) shown++;
            });
            heads.forEach(h => { h.style.display = q ? "none" : ""; });
            if (empty) empty.style.display = shown ? "none" : "block";
        });
    }

    // ---------- Contact form (Netlify Forms) ----------
    const form = document.getElementById("contactForm");
    const msg = document.getElementById("formMessage");
    if (form && msg) {
        form.addEventListener("submit", function (e) {
            e.preventDefault();
            const name = form.elements["name"].value.trim();
            const email = form.elements["email"].value.trim();
            const message = form.elements["message"].value.trim();
            if (!name || !email || !message) {
                msg.className = "error";
                msg.textContent = "Please fill in all fields.";
                return;
            }
            msg.className = "";
            msg.textContent = "Sending…";
            const body = new URLSearchParams(new FormData(form)).toString();
            fetch("/", {
                method: "POST",
                headers: { "Content-Type": "application/x-www-form-urlencoded" },
                body: body
            })
                .then(r => {
                    if (!r.ok) throw new Error(String(r.status));
                    msg.className = "ok";
                    msg.textContent = "Thanks! Your message has been sent.";
                    form.reset();
                })
                .catch(() => {
                    msg.className = "error";
                    msg.textContent = "Something went wrong. Please email bradley.martin@shu.edu directly.";
                });
        });
    }
});
