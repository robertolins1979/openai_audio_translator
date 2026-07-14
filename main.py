import os
import sys
import time
from dotenv import load_dotenv
from openai import OpenAI

def main():
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")

    load_dotenv()
    if not os.environ.get("OPENAI_API_KEY"):
        print("Erro: A variável OPENAI_API_KEY não foi encontrada no arquivo .env.")
        sys.exit(1)

    client = OpenAI()

    print("=== Iniciando Pipeline de Tradução de Áudio (TTS & Whisper) ===")

    # 1. Gerar áudio inicial em português (Text-to-Speech)
    texto_inicial = (
        "Olá! Este é um exemplo prático e didático utilizando as APIs de voz da OpenAI. "
        "Estamos gerando este áudio em português para depois testar a transcrição com Whisper."
    )
    caminho_input = "input_portuguese.mp3"
    
    print(f"\n1. Gerando áudio de entrada em português com TTS (Voz: alloy)...")
    print(f"   Texto original: '{texto_inicial}'")
    
    try:
        start_time = time.time()
        # Chama a API de síntese de voz (TTS)
        response_tts_pt = client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=texto_inicial
        )
        # Salva o arquivo de áudio retornado localmente
        response_tts_pt.write_to_file(caminho_input)
        print(f"   -> Áudio salvo com sucesso em '{caminho_input}' ({time.time() - start_time:.2f}s).")
    except Exception as e:
        print(f"Erro ao gerar áudio de entrada: {e}")
        sys.exit(1)

    # 2. Transcrever o áudio gerado de volta para texto (Whisper)
    print(f"\n2. Enviando o arquivo '{caminho_input}' para transcrição com Whisper-1...")
    
    try:
        start_time = time.time()
        with open(caminho_input, "rb") as arquivo_audio:
            # Chama a API de transcrição de áudio
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=arquivo_audio
            )
        texto_transcrito = transcription.text
        print(f"   -> Transcrição concluída ({time.time() - start_time:.2f}s):")
        print(f"   💬 '{texto_transcrito}'")
    except Exception as e:
        print(f"Erro ao transcrever áudio: {e}")
        sys.exit(1)

    # 3. Traduzir o texto transcrito para outro idioma usando GPT-4o-mini
    idioma_destino = "Inglês"
    print(f"\n3. Traduzindo a transcrição para o '{idioma_destino}' usando gpt-4o-mini...")
    
    try:
        start_time = time.time()
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": f"Você é um tradutor especialista. Traduza o texto do usuário para o idioma solicitado: {idioma_destino}. Retorne APENAS a tradução direta, sem comentários adicionais."},
                {"role": "user", "content": texto_transcrito}
            ],
            temperature=0.3
        )
        texto_traduzido = completion.choices[0].message.content.strip()
        print(f"   -> Tradução concluída ({time.time() - start_time:.2f}s):")
        print(f"   💬 '{texto_traduzido}'")
    except Exception as e:
        print(f"Erro ao traduzir o texto: {e}")
        sys.exit(1)

    # 4. Gerar novo áudio com o texto traduzido (Text-to-Speech)
    caminho_output = "output_english.mp3"
    print(f"\n4. Gerando áudio final em inglês com TTS (Voz: nova)...")
    
    try:
        start_time = time.time()
        # Chama a API de síntese de voz (TTS) para o novo texto
        response_tts_en = client.audio.speech.create(
            model="tts-1",
            voice="nova",
            input=texto_traduzido
        )
        # Salva o áudio traduzido
        response_tts_en.write_to_file(caminho_output)
        print(f"   -> Áudio traduzido salvo com sucesso em '{caminho_output}' ({time.time() - start_time:.2f}s).")
    except Exception as e:
        print(f"Erro ao gerar áudio de saída: {e}")
        sys.exit(1)

    print("\n=======================================================")
    print(" Pipeline concluído com sucesso!")
    print(f" - Áudio de Entrada (PT): {caminho_input}")
    print(f" - Áudio Traduzido (EN):  {caminho_output}")
    print("=======================================================")

if __name__ == "__main__":
    main()
