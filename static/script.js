const botoes = document.querySelectorAll("button");
const mensagens = document.getElementById("mensagens");

botoes.forEach(botao => {
    botao.addEventListener("click", () => {
        fetch("/clicar", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ botao: botao.dataset.botao })
        })
        .then(res => res.json())
        .then(data => {
            if(data.erro){
                alert(data.erro);
            } else {
                const msg = `Clique nº ${data.sequencial} registado em ${data.data_hora}`;
                mensagens.innerHTML = msg;
            }
        })
        .catch(err => console.error(err));
    });
});
