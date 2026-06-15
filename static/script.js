document.addEventListener("DOMContentLoaded", () => {

    const imagem = document.getElementById("imagem");
    const preview = document.getElementById("previewImagem");

    if (imagem && preview) {

        imagem.addEventListener("change", () => {

            const arquivo = imagem.files[0];

            if (arquivo) {

                const reader = new FileReader();

                reader.onload = function(e) {

                    preview.src = e.target.result;
                    preview.style.display = "block";

                };

                reader.readAsDataURL(arquivo);

            } else {

                preview.style.display = "none";

            }

        });

    }

});


/* LOGIN ADMIN */

const loginForm = document.getElementById("loginForm");

if (loginForm) {

    loginForm.addEventListener("submit", (e) => {

        e.preventDefault();

        const usuario =
            document.getElementById("usuario").value;

        const senha =
            document.getElementById("senha").value;

        if (
            usuario === "admin" &&
            senha === "limpa123"
        ) {

            localStorage.setItem(
                "adminLogado",
                "true"
            );

            window.location.href = "/admin";

        } else {

            document.getElementById("erroLogin")
                .innerText =
                "Usuário ou senha inválidos.";

        }

    });

}


/* PROTEÇÃO DA ÁREA ADMIN */

if (
    window.location.pathname === "/admin"
) {

    if (
        localStorage.getItem(
            "adminLogado"
        ) !== "true"
    ) {

        window.location.href =
            "/login";

    }

}


/* LOGOUT */

const logout =
    document.getElementById("logout");

if (logout) {

    logout.addEventListener("click", () => {

        localStorage.removeItem(
            "adminLogado"
        );

        window.location.href =
            "/login";

    });

}

document.addEventListener("DOMContentLoaded", () => {

    const canvas = document.getElementById("graficoStatus");

    if (canvas && typeof Chart !== "undefined") {

        new Chart(canvas, {
            type: "pie",
            data: {
                labels: [
                    "Abertos",
                    "Em análise",
                    "Resolvidos"
                ],
                datasets: [{
                    data: [
                        abertos,
                        analise,
                        resolvidos
                    ]
                }]
            }
        });

    }

});