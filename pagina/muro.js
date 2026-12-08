let lista = document.querySelector("#lista"); 
let boton = document.querySelector("button"); 
boton.addEventListener("click", () => { 
    let texto = prompt("Escribe tu recado (ej. Alonso: hola)"); 
    if (texto) { 
        lista.innerHTML += "<li>" + texto + "</li>"; 
    } 
});
