# Registo de Cliques

Aplicação web desenvolvida para avaliação das disciplinas ATD e LP.

## Funcionalidades
- Registo de cliques em 4 botões
- Contador sequencial diário
- Visualização dinâmica do número de clique e data/hora
- Base de dados SQLite

## Estrutura
- `app.py` → Rotas Flask e lógica
- `database.py` → Inicializa a base de dados
- `templates/index.html` → Página principal
- `static/style.css` → Estilo
- `static/script.js` → JS para atualizações sem refresh

## Como usar
1. Inicializar a base de dados: `python database.py`
2. Executar a app: `python app.py`
3. Abrir no navegador: `http://localhost:3000`
