from dotenv import load_dotenv 
from pytubefix import YouTube
from google import genai
from google.genai.errors import APIError
import whisper
import os

load_dotenv()

# --- Configuração ---
# Uso do modelo 'gemini-2.0-flash' 
GEMINI_MODEL = 'gemini-2.0-flash' 
WHISPER_MODEL = "base" # Escolha do tamanho do modelo do Whisper
# --------------------

def download_audio(video_url, output_path="."):
    """Baixa apenas a trilha de áudio de um vídeo do YouTube."""
    try:
        yt = YouTube(video_url)
        audio_stream = yt.streams.filter(only_audio=True).first()
        
        if not audio_stream:
            print("Nenhuma trilha de áudio encontrada.")
            return None
        
        # O Pytube irá garantir um nome de arquivo seguro
        file_name = f"{yt.video_id}_audio"
        out_file = audio_stream.download(output_path=output_path, filename_prefix=file_name)
        
        print(f"Áudio baixado com sucesso: {out_file}")
        return out_file
        
    except Exception as e:
        print(f"Ocorreu um erro ao baixar o áudio: {e}")
        return None

def transcribe_audio(audio_file_path):
    """Transcreve o arquivo de áudio usando o modelo Whisper."""
    if not audio_file_path or not os.path.exists(audio_file_path):
        return None
    
    print("\n[INFO] Carregando e transcrevendo com Whisper...")
    model = whisper.load_model(WHISPER_MODEL) 
    result = model.transcribe(audio_file_path, language="pt", fp16=False)
    
    print("[INFO] Transcrição concluída.")
    return result["text"]

def summarize_text_with_gemini(transcription):
    """Gera um resumo da transcrição usando o Gemini."""
    if not transcription:
        return "Transcrição vazia. Não é possível gerar o resumo."

    # Configura o cliente Gemini (lê a chave da variável de ambiente)
    client = genai.Client()

    prompt = f"""
    Com base na transcrição do vídeo do YouTube abaixo, crie um resumo detalhado e bem estruturado.
    O resumo deve:
    1. Ter um título conciso.
    2. Ser dividido em seções com marcadores para as ideias principais.
    3. Ser escrito em português (Brasil).

    TRANSCRIÇÃO:
    ---
    {transcription}
    ---
    """

    try:
        print(f"[INFO] Gerando resumo com o modelo {GEMINI_MODEL}...")
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )
        return response.text
        
    except APIError as e:
        return f"[ERRO] Falha na API do Gemini: {e}"
    except Exception as e:
        return f"[ERRO] Ocorreu um erro inesperado: {e}"

def analyze_youtube_video(video_url):
    """Fluxo principal para analisar o vídeo."""
    temp_dir = "temp_audio"
    os.makedirs(temp_dir, exist_ok=True)
    
    print(f"--- Iniciando análise do vídeo: {video_url} ---")
    
    # 1. Baixar o Áudio
    print("[FLUXO] 1. Tentando baixar o áudio...")
    audio_file_path = download_audio(video_url, output_path=temp_dir)
    if not audio_file_path:
        print("Análise abortada devido à falha no download.")
        return

    # 2. Transcrever
    print("[FLUXO] 2. Download concluído. Iniciando transcrição com Whisper...")
    transcription = transcribe_audio(audio_file_path)
    if not transcription:
        print("Análise abortada: Transcrição falhou.")
        return
        
    # 3. Resumir com Gemini
    print("[FLUXO] 3. Transcrição bem-sucedida. Enviando texto para o Gemini...")
    summary = summarize_text_with_gemini(transcription)

    # 4. Limpeza (Opcional, mas boa prática)
    os.remove(audio_file_path)
    if not os.listdir(temp_dir):
        os.rmdir(temp_dir)

    print("\n--- RESUMO FINAL DO VÍDEO ---")
    print(summary)
    return summary #retorna, a string do resumo


# Para executar o analisador:
# COLOQUE A URL DO VÍDEO AQUI
# video_to_analyze = "https://www.youtube.com/watch?v=EXAMPLE_VIDEO_ID" 
# analyze_youtube_video(video_to_analyze)