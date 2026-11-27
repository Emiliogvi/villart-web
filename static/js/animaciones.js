const encabezado = document.querySelector(".encabezado");

if (encabezado) {
    const actualizarSombra = () => {
        encabezado.classList.toggle("con-desplazamiento", window.scrollY > 12);
    };

    actualizarSombra();
    window.addEventListener("scroll", actualizarSombra, { passive: true });
}

// Entrada suave de las fotos: solo se anima la primera vez que aparecen.
if ("IntersectionObserver" in window) {
    const fotos = document.querySelectorAll(
        ".colecciones-grid img, .productos-grid img, .tipos-grid img, .proceso-foto"
    );

    const observarFotos = new IntersectionObserver((entradas, observador) => {
        for (const entrada of entradas) {
            if (entrada.isIntersecting) {
                entrada.target.classList.remove("fuera-de-vista");
                observador.unobserve(entrada.target);
            }
        }
    }, { rootMargin: "0px 0px -40px 0px" });

    for (const foto of fotos) {
        if (foto.getBoundingClientRect().top > window.innerHeight) {
            foto.classList.add("foto-animada", "fuera-de-vista");
            observarFotos.observe(foto);
        }
    }
}

// Galería de la página de producto: cambia la foto grande al tocar una miniatura.
for (const galeria of document.querySelectorAll("[data-galeria]")) {
    const principal = galeria.querySelector("[data-galeria-principal]");
    const botones = galeria.querySelectorAll("[data-galeria-foto]");

    for (const boton of botones) {
        boton.addEventListener("click", () => {
            principal.src = boton.dataset.galeriaFoto;
            principal.alt = boton.dataset.galeriaAlt;
            for (const otro of botones) otro.removeAttribute("aria-current");
            boton.setAttribute("aria-current", "true");
        });
    }
}
