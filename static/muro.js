const lista = document.querySelector("#lista");
const formulario = document.querySelector("#formulario");

async function imagenDe(pokemon) {
  const respuesta = await fetch(`https://pokeapi.co/api/v2/pokemon/${pokemon}`);
  if (!respuesta.ok) {
    return "";
  }
  const datos = await respuesta.json();
  return datos.sprites.front_default;
}


async function cargarRecados() {
    const respuesta = await fetch("/api/recados/");
    const recados = await respuesta.json();
    lista.innerHTML = "";
    for (const recado of recados) {
      const li = document.createElement("li");
      const img = document.createElement("img");
      img.src = await imagenDe(recado.avatar);
      img.alt = recado.avatar;
      const autor = document.createElement("b");
      autor.textContent = recado.autor + ": ";
      const texto = document.createElement("span");
      texto.textContent = recado.texto;
      const boton = document.createElement("button");
      boton.className = "like";
      boton.textContent = "♥ " + recado.likes;
      boton.addEventListener("click", async () => {
        await fetch(`/api/recados/${recado.id}/like/`, { method: "POST" });
        cargarRecados();
      });
      li.append(img, document.createElement("br"), autor, texto);
      li.append(document.createElement("br"), boton);
      lista.append(li);
    }
}

formulario.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const nuevo = {
    autor: document.querySelector("#autor").value,
    texto: document.querySelector("#texto").value,
    avatar: document.querySelector("#avatar").value || "pikachu",
  };
  const respuesta = await fetch("/api/recados/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(nuevo),
  });
  if (respuesta.ok) {
    document.querySelector("#texto").value = "";
    cargarRecados();
  } else {
    alert("El recado no es válido (vacío o de más de 280 letras).");
  }
});

cargarRecados();
