from flask import Flask, render_template, request, redirect, url_for
from analyzer import analyze_youtube_video # Importa sua função principal
import os
import sys

template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')

# Criar a instância do Flask
app = Flask(__name__, template_folder=template_dir)

# Rota principal (GET): Exibe o formulário
@app.route('/')
def home():
    # Renderiza o formulário HTML inicial
    return render_template('index.html')

# Rota de processamento (POST): Recebe a URL e gera o resumo
@app.route('/analyze', methods=['POST'])
def analyze():
    # 1. Pega a URL enviada pelo formulário
    video_url = request.form.get('video_url')
    
    if not video_url:
        return redirect(url_for('home'))

    # 2. Chama a sua função de análise!
    # O analyze_youtube_video precisa ser modificado para RETORNAR o resumo,
    # e não apenas imprimi-lo (veja o Passo 4)
    summary_text = analyze_youtube_video(video_url)
    
    # 3. Renderiza a página de resultados com o resumo
    return render_template('result.html', summary=summary_text, url=video_url)


if __name__ == '__main__':
    # Configuração para rodar o servidor Flask
    app.run(debug=True)