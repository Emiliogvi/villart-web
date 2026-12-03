// «Mi lista»: las piezas que la persona guarda para consultar por WhatsApp (o Instagram).
// Se guarda solo en su navegador (localStorage): no necesita cuenta ni pagos.

const CLAVE = "villart-lista";

const leerLista = () => {
    try {
        const datos = JSON.parse(localStorage.getItem(CLAVE));
        return Array.isArray(datos) ? datos : [];
    } catch {
        return [];
    }
};

const guardarLista = (lista) => {
    try {
        localStorage.setItem(CLAVE, JSON.stringify(lista));
    } catch {
        // Navegación privada o almacenamiento lleno: la lista simplemente no persiste.
    }
    actualizarPagina();
};

const estaGuardado = (slug) => leerLista().some((pieza) => pieza.slug === slug);

const alternar = (slug) => {
    const lista = leerLista();
    guardarLista(
        lista.some((pieza) => pieza.slug === slug)
            ? lista.filter((pieza) => pieza.slug !== slug)
            : [...lista, { slug, talla: "" }]
    );
};

function actualizarPagina() {
    const lista = leerLista();

    for (const contador of document.querySelectorAll("[data-lista-contador]")) {
        contador.textContent = lista.length;
        contador.hidden = lista.length === 0;
    }

    for (const boton of document.querySelectorAll("[data-lista-agregar]")) {
        const guardado = estaGuardado(boton.dataset.listaAgregar);
        boton.setAttribute("aria-pressed", String(guardado));
        const texto = boton.querySelector("[data-lista-texto]");
        if (texto) {
            texto.dataset.textoOriginal ??= texto.textContent;
            texto.textContent = guardado ? texto.dataset.listaTexto : texto.dataset.textoOriginal;
        }
    }
}

document.addEventListener("click", (evento) => {
    const boton = evento.target.closest("[data-lista-agregar]");
    if (boton) alternar(boton.dataset.listaAgregar);
});

window.addEventListener("storage", (evento) => {
    if (evento.key === CLAVE) actualizarPagina();
});

actualizarPagina();

// Página «Mi lista»

const contenedor = document.querySelector("[data-mi-lista]");

if (contenedor) {
    const plantilla = document.querySelector("[data-lista-plantilla]");
    const piezas = contenedor.querySelector("[data-lista-piezas]");
    const total = contenedor.querySelector("[data-lista-total]");
    const enlaceEnviar = contenedor.querySelector("[data-lista-enviar]");
    const avisoCopiado = contenedor.querySelector("[data-lista-copiado]");
    const porInstagram = contenedor.dataset.contacto === "instagram";
    let mensaje = "";
    const formatoPesos = new Intl.NumberFormat("es-CO", { maximumFractionDigits: 0 });
    let productos = [];

    const mostrarEstado = (estado) => {
        for (const bloque of contenedor.querySelectorAll("[data-lista-estado]")) {
            bloque.hidden = bloque.dataset.listaEstado !== estado;
        }
    };

    const actualizarResumen = () => {
        const lista = leerLista();
        const tallas = Object.fromEntries(lista.map((pieza) => [pieza.slug, pieza.talla]));

        const conPrecio = productos.filter((p) => p.precio);
        const suma = conPrecio.reduce((acumulado, p) => acumulado + p.precio, 0);
        const sinPrecio = productos.length - conPrecio.length;
        total.textContent = conPrecio.length
            ? `Total aproximado: $ ${formatoPesos.format(suma)}` +
              (sinPrecio ? ` + ${sinPrecio} pieza${sinPrecio > 1 ? "s" : ""} con precio a consultar` : "")
            : `${productos.length} pieza${productos.length > 1 ? "s" : ""} con precio a consultar`;

        const lineas = productos.map((p, i) => {
            const talla = tallas[p.slug] && tallas[p.slug] !== "No aplica" ? ` · talla ${tallas[p.slug]}` : "";
            return `${i + 1}. ${p.nombre} (ref. ${p.referencia})${talla} · ${p.precio_texto}`;
        });
        mensaje = ["Hola, Villart. Me interesan estas piezas:", ...lineas].join("\n");
        if (!porInstagram) {
            enlaceEnviar.href = `${contenedor.dataset.contactoUrl}?text=${encodeURIComponent(mensaje)}`;
        }
    };

    // Instagram no deja llevar el mensaje escrito: se copia la lista para que la persona la pegue.
    if (porInstagram) {
        // Copia en el mismo toque, antes de que se abra Instagram (si no, algunos
        // navegadores ya no dejan copiar porque la página perdió el foco).
        const copiarAlToque = (texto) => {
            const area = document.createElement("textarea");
            area.value = texto;
            area.setAttribute("readonly", "");
            area.style.position = "fixed";
            area.style.opacity = "0";
            document.body.append(area);
            area.select();
            area.setSelectionRange(0, texto.length);
            let copiado = false;
            try {
                copiado = document.execCommand("copy");
            } catch {
                copiado = false;
            }
            area.remove();
            return copiado;
        };

        enlaceEnviar.addEventListener("click", async () => {
            let copiado = copiarAlToque(mensaje);
            if (!copiado && navigator.clipboard) {
                try {
                    await navigator.clipboard.writeText(mensaje);
                    copiado = true;
                } catch {
                    copiado = false;
                }
            }
            avisoCopiado.textContent = copiado
                ? "¡Lista copiada! Pégala en el chat de Instagram de Villart."
                : "No pudimos copiar tu lista. Escríbenos en Instagram las referencias que te interesan.";
        });
    }

    const dibujar = () => {
        const lista = leerLista();
        const tallas = Object.fromEntries(lista.map((pieza) => [pieza.slug, pieza.talla]));
        productos = productos.filter((p) => lista.some((pieza) => pieza.slug === p.slug));

        if (!productos.length) {
            mostrarEstado("vacia");
            return;
        }

        piezas.replaceChildren(...productos.map((p) => {
            const fila = plantilla.content.cloneNode(true);
            const campo = (nombre) => fila.querySelector(`[data-campo="${nombre}"]`);

            campo("enlace").href = p.url;
            campo("imagen").src = p.imagen;
            campo("nombre").href = p.url;
            campo("nombre").textContent = p.nombre;
            campo("referencia").textContent = `Ref. ${p.referencia}`;
            campo("precio").textContent = p.precio_texto;

            if (p.pide_talla) {
                const selector = campo("talla").querySelector("select");
                campo("talla").hidden = false;
                selector.value = tallas[p.slug] || "";
                selector.setAttribute("aria-label", `Talla para ${p.nombre}`);
                selector.addEventListener("change", () => {
                    guardarLista(leerLista().map((pieza) =>
                        pieza.slug === p.slug ? { ...pieza, talla: selector.value } : pieza
                    ));
                    actualizarResumen();
                });
            }

            campo("quitar").setAttribute("aria-label", `Quitar ${p.nombre} de mi lista`);
            campo("quitar").addEventListener("click", () => {
                guardarLista(leerLista().filter((pieza) => pieza.slug !== p.slug));
                dibujar();
            });
            return fila;
        }));

        mostrarEstado("llena");
        actualizarResumen();
    };

    const cargar = async () => {
        const lista = leerLista();
        if (!lista.length) {
            mostrarEstado("vacia");
            return;
        }
        try {
            const url = `${contenedor.dataset.urlDatos}?slugs=${encodeURIComponent(lista.map((p) => p.slug).join(","))}`;
            const respuesta = await fetch(url);
            if (!respuesta.ok) throw new Error(respuesta.status);
            productos = (await respuesta.json()).productos;
        } catch {
            // Sin conexión: no se borra nada, solo se avisa.
            contenedor.querySelector("[data-lista-estado='cargando']").textContent =
                "No pudimos cargar tu lista. Revisa tu conexión y recarga la página.";
            return;
        }
        // Quita de la lista las piezas que ya no están publicadas.
        guardarLista(lista.filter((pieza) => productos.some((p) => p.slug === pieza.slug)));
        dibujar();
    };

    cargar();
}
