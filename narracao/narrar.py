"""Narração do Salmo 23:4 com o Gemini, em UMA única chamada.

Como usar (Python 3, sem instalar nada):
    python narrar.py
O programa pede a chave sem mostrá-la na tela e cria narracao.wav nesta pasta.
"""
import base64, getpass, json, os, sys, urllib.error, urllib.request

MODELO = "gemini-3.8-flash-tts"
VOZ = "Algieba"  # suave. Alternativas: Sulafat (calorosa), Gacrux (madura), Enceladus (sussurrada)
BASE = "Narrador brasileiro, português do Brasil, voz grave e próxima do microfone, íntima, sem tom de locutor. "

# (texto falado, direção de tom e velocidade)
TRECHOS = [
    ("Está com MEDO do que vem aí? <long pause>",
     "Pergunta direta e empática, quase um segredo, ritmo ágil, cerca de 2 segundos"),
    ("Ainda que eu andasse pelo vale da sombra da morte, <long pause>",
     "Sombrio e contido, volume baixo, ritmo moderado, tensão crescente, cerca de 3,5 segundos"),
    ("não temeria mal algum, <long pause>",
     "Firme e sereno, a coragem aparece, ritmo pausado, cerca de 1,7 segundo"),
    ("porque TU estás comigo; <long pause>",
     "Ponto alto emocional: alívio e ternura, voz aquecida e mais aberta, lento, cerca de 2,3 segundos"),
    ("a tua vara e o teu cajado me consolam. <long pause>",
     "Acolhedor e tranquilo, ritmo calmo e fluido, final suave, cerca de 3 segundos"),
    ("Salmo vinte e três, versículo quatro.",
     "Baixo, reverente, conclusivo, cerca de 1,8 segundo"),
]


def main():
    if os.path.exists("narracao.wav"):
        sys.exit("narracao.wav já existe. Apague ou renomeie o arquivo para gerar outra narração.")
    chave = os.environ.get("GEMINI_API_KEY") or getpass.getpass("Chave da API do Gemini: ")
    corpo = {
        "model": MODELO,
        "input": [{"type": "user_input", "content": [
            {"type": "text", "text": texto,
             "annotations": [{"type": "speech_metadata", "style": BASE + estilo}]}
            for texto, estilo in TRECHOS]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": VOZ}]},
    }
    pedido = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(corpo).encode(),
        headers={"x-goog-api-key": chave.strip(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(pedido, timeout=180) as r:
            bruto = r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"O Gemini recusou o pedido ({e.code}):\n{e.read().decode(errors='replace')}")
    # guarda a resposta antes de tudo, para nunca precisar de uma segunda chamada
    with open("resposta_gemini.json", "wb") as f:
        f.write(bruto)
    audios = [c["data"] for passo in json.loads(bruto).get("steps", [])
              if passo.get("type") == "model_output"
              for c in passo.get("content", []) if c.get("type") == "audio"]
    if not audios:
        sys.exit("A resposta veio sem áudio. Envie o arquivo resposta_gemini.json para o Claude.")
    with open("narracao.wav", "wb") as f:
        f.write(base64.b64decode(audios[-1]))
    print("Pronto: narracao.wav")


if __name__ == "__main__":
    main()
