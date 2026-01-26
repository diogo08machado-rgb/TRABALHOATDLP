from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
from database import init_db

app = Flask(__name__)

# Inicializa a base de dados ao arrancar a aplicação
init_db()

def get_db_connection():
    """Cria uma conexão com a base de dados SQLite."""
    conn = sqlite3.connect('cliques.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Rota principal que carrega a interface da aplicação."""
    return render_template('index.html')

@app.route('/registar_clique', methods=['POST'])
def registar_clique():
    """Regista um clique na base de dados com lógica de contador diário."""
    data = request.json
    botao = data.get('botao')
    
    agora = datetime.now()
    data_hoje = agora.strftime('%Y-%m-%d')
    data_hora_formatada = agora.strftime('%Y-%m-%d %H:%M:%S')

    conn = get_db_connection()
    cursor = conn.cursor()

    # Lógica de Negócio: Calcular o sequencial do dia
    # Verifica quantos cliques já ocorreram hoje
    cursor.execute('''
        SELECT MAX(sequencial_dia) FROM cliques 
        WHERE data_hora LIKE ?
    ''', (f'{data_hoje}%',))
    
    resultado = cursor.fetchone()[0]
    sequencial = (resultado + 1) if resultado else 1

    # Inserir o novo clique
    cursor.execute('''
        INSERT INTO cliques (botao_identificado, sequencial_dia, data_hora)
        VALUES (?, ?, ?)
    ''', (botao, sequencial, data_hora_formatada))
    
    conn.commit()
    conn.close()

    return jsonify({
        'status': 'sucesso',
        'sequencial': sequencial,
        'total_dia': sequencial, # O sequencial já representa o total de hoje
        'data': agora.strftime('%d/%m/%Y'),
        'hora': agora.strftime('%H:%M:%S')
    })

@app.route('/get_total_dia')
def get_total_dia():
    """Retorna o total de cliques realizados hoje."""
    agora = datetime.now()
    data_hoje = agora.strftime('%Y-%m-%d')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT MAX(sequencial_dia) FROM cliques 
        WHERE data_hora LIKE ?
    ''', (f'{data_hoje}%',))
    resultado = cursor.fetchone()[0]
    conn.close()
    
    return jsonify({'total': resultado if resultado else 0})

@app.route('/ver_cliques')
def ver_cliques():
    """Rota para visualizar os registos do dia atual."""
    from datetime import datetime
    hoje = datetime.now().strftime('%Y-%m-%d')
    
    conn = get_db_connection()
    # Filtra apenas registos que começam com a data de hoje (YYYY-MM-DD)
    cliques = conn.execute(
        'SELECT * FROM cliques WHERE data_hora LIKE ? ORDER BY id DESC', 
        (f'{hoje}%',)
    ).fetchall()
    conn.close()
    return render_template('ver_cliques.html', cliques=cliques, data_hoje=hoje)

@app.route('/exportar_csv')
def exportar_csv():
    """Gera um ficheiro CSV com todos os registos para download."""
    import io
    import csv
    from flask import Response

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, botao_identificado, sequencial_dia, data_hora FROM cliques ORDER BY id ASC')
    rows = cursor.fetchall()
    conn.close()

    # Criar um buffer em memória para o CSV
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Cabeçalhos do CSV organizados para Excel
    writer.writerow(['ID Registro', 'Botão Clicado', 'Sequencial do Dia', 'Data e Hora'])
    
    for row in rows:
        writer.writerow(row)

    output.seek(0)
    
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=relatorio_cliques.csv"}
    )

if __name__ == '__main__':
    # Bind na porta 5000 para o Replit
    app.run(host='0.0.0.0', port=5000, debug=True)
