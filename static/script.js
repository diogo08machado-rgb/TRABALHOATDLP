document.addEventListener('DOMContentLoaded', () => {
    const botoes = document.querySelectorAll('button[data-botao]');
    const displayMensagem = document.getElementById('mensagens');
    const displayTotalDia = document.getElementById('total-dia');

    // Função para carregar o total inicial do dia
    async function carregarTotalDia() {
        try {
            const response = await fetch('/get_total_dia');
            const data = await response.json();
            displayTotalDia.innerText = data.total;
        } catch (error) {
            console.error('Erro ao carregar total:', error);
        }
    }

    carregarTotalDia();

    botoes.forEach(botao => {
        botao.addEventListener('click', async () => {
            const nomeBotao = botao.getAttribute('data-botao');
            
            try {
                // Fetch API para registar o clique sem refresh
                const response = await fetch('/registar_clique', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ botao: nomeBotao }),
                });

                const data = await response.json();

                if (data.status === 'sucesso') {
                    // Atualiza o contador do dia
                    displayTotalDia.innerText = data.total_dia;

                    // Atualiza a interface com a mensagem de confirmação
                    displayMensagem.innerHTML = `
                        <div style="color: #27ae60;">
                            ✅ Clique nº <strong>${data.sequencial}</strong> registado!<br>
                            <small>Botão: ${nomeBotao} | em ${data.data} às ${data.hora}</small>
                        </div>
                    `;
                }
            } catch (error) {
                console.error('Erro:', error);
                displayMensagem.innerText = 'Erro ao registar clique.';
            }
        });
    });
});
