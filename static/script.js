document.addEventListener('DOMContentLoaded', () => {
    const botoes = document.querySelectorAll('button[data-botao]');
    const displayMensagem = document.getElementById('mensagens');
    const displayTotalDia = document.getElementById('total-dia');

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
            
            // Feedback visual imediato
            displayMensagem.innerText = 'A processar registo...';
            
            try {
                const response = await fetch('/registar_clique', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ botao: nomeBotao }),
                });

                const data = await response.json();

                if (data.status === 'sucesso') {
                    displayTotalDia.innerText = data.total_dia;
                    displayMensagem.innerHTML = `
                        <span class="success-msg">
                            ✓ Registo #${data.sequencial} efetuado com sucesso às ${data.hora}
                        </span>
                    `;
                    
                    // Pequena animação no contador
                    displayTotalDia.style.transform = 'scale(1.2)';
                    setTimeout(() => displayTotalDia.style.transform = 'scale(1)', 200);
                }
            } catch (error) {
                console.error('Erro:', error);
                displayMensagem.innerText = 'Erro na comunicação com o servidor.';
            }
        });
    });
});
