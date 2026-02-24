import os
import time
from rich.console import Console
from core.speech import ouvir_offline, falar_offline
from core.llm import perguntar_ollama
from commands.spotify_control import spotify_play, spotify_pause, spotify_next, spotify_prev, spotify_volume, spotify_buscar
from commands.file_manager import organizar_pasta
from commands.system_control import abrir_app, executar_comando
from core.gui import JarvisGUI

console = Console()
gui = JarvisGUI()

def main():
    falar_offline("J.A.R.V.I.S. Ultimate Offline 2026 inicializado. Bom dia, Nicolas.")
    gui.log("Jarvis pronto - Modo 100% OFFLINE")

    while True:
        comando = ouvir_offline()
        if not comando:
            continue

        if "jarvis" not in comando and "ei jarvis" not in comando:
            continue

        comando = comando.replace("jarvis", "").replace("ei", "").strip()

        gui.log(f"Você: {comando}")

        if "sair" in comando or "desligar" in comando:
            falar_offline("Desligando. Foi uma honra, senhor.")
            break

        # Spotify (controle do app desktop - 100% offline)
        elif "tocar" in comando or "música" in comando or "spotify" in comando:
            if "próxima" in comando or "next" in comando:
                spotify_next()
            elif "pause" in comando or "pausar" in comando:
                spotify_pause()
            elif "volume" in comando:
                nivel = 50
                if "aumenta" in comando: nivel = 80
                if "diminui" in comando: nivel = 20
                spotify_volume(nivel)
            else:
                musica = comando.replace("tocar", "").replace("música", "").strip()
                spotify_buscar(musica)

        # Organização de pastas
        elif "organizar" in comando and "pasta" in comando:
            organizar_pasta(os.path.expanduser("~/Downloads"))

        # Perguntas inteligentes (Ollama local)
        elif any(word in comando for word in ["o que", "quem", "como", "por que", "me diga", "explica"]):
            resposta = perguntar_ollama(comando)
            falar_offline(resposta)

        # Comandos do sistema
        elif "abrir" in comando:
            app = comando.replace("abrir", "").strip()
            abrir_app(app)

        elif "comando" in comando:
            cmd = comando.replace("comando", "").strip()
            executar_comando(cmd)

        else:
            resposta = perguntar_ollama(comando)
            falar_offline(resposta)

if __name__ == "__main__":
    main()