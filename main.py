import tkinter as tk
from tkinter import filedialog
import vlc
import os

class KaraokePlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Karaokê Player 🎤")
        self.root.geometry("500x300")

        # Instância VLC
        self.instance = vlc.Instance("--input-repeat=-1", "--fullscreen")
        self.player = self.instance.media_player_new()

        # Botões principais
        tk.Button(root, text="Abrir Vídeo", command=self.open_file).pack(pady=5)
        tk.Button(root, text="Play/Pause", command=self.play_pause).pack(pady=5)

        # Controle de velocidade
        tk.Label(root, text="Velocidade").pack()
        self.speed_scale = tk.Scale(root, from_=0.5, to=2.0, resolution=0.1,
                                    orient="horizontal", command=self.set_speed)
        self.speed_scale.set(1.0)
        self.speed_scale.pack(pady=5)

        # Controle de pitch (nota musical, +/- semitons)
        tk.Label(root, text="Pitch (semitons)").pack()
        self.pitch_scale = tk.Scale(root, from_=-6, to=6, resolution=1,
                                    orient="horizontal", command=self.set_pitch)
        self.pitch_scale.set(0)
        self.pitch_scale.pack(pady=5)

        # Status
        self.status_label = tk.Label(root, text="Nenhum arquivo carregado")
        self.status_label.pack(pady=10)

        self.media = None

    def open_file(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Arquivos de vídeo", "*.mp4 *.avi *.mkv *.mov"), ("Todos", "*.*")]
        )
        if filepath:
            self.media = self.instance.media_new(filepath)
            self.player.set_media(self.media)
            self.status_label.config(text=f"Tocando: {os.path.basename(filepath)}")
            self.player.play()

    def play_pause(self):
        if self.player.is_playing():
            self.player.pause()
        else:
            self.player.play()

    def set_speed(self, val):
        speed = float(val)
        self.player.set_rate(speed)

    def set_pitch(self, val):
        semitons = int(val)
        # ⚠️ Pitch-shift requer filtro de áudio VLC
        # Estamos simulando via parâmetro de transposição
        # OBS: pode ser necessário ativar o módulo 'scaletempo-pitch' no VLC
        if self.media:
            self.media.add_option(f"audio-filter=scaletempo,pitch")
            self.media.add_option(f"pitch-shift={semitons}")

if __name__ == "__main__":
    root = tk.Tk()
    app = KaraokePlayer(root)
    root.mainloop()
