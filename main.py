import sys
import os
import subprocess

from pathlib import Path

from PyQt5 import QtWidgets
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QPoint
from tkinter import filedialog

from pytube import YouTube, Playlist

from interface import Ui_MainWindow


# =========================
# MAIN WINDOW
# =========================

class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()

        self.setupUi(self)

        # Pasta selecionada
        self.folder = ""

        # Eventos
        self.downloadButton.clicked.connect(
            self.clickBtn
        )

        self.pastaButton.clicked.connect(
            self.browserFolder
        )

    # =========================
    # MOVER JANELA
    # =========================

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:
            self.oldPosition = event.globalPos()

    def mouseMoveEvent(self, event):

        try:

            delta = QPoint(
                event.globalPos() - self.oldPosition
            )

            self.move(
                self.x() + delta.x(),
                self.y() + delta.y()
            )

            self.oldPosition = event.globalPos()

        except:
            pass

    # =========================
    # ESCOLHER PASTA
    # =========================

    def browserFolder(self):

        folder = filedialog.askdirectory()

        if folder:

            self.folder = folder

            self.diretorioInput.setText(
                folder
            )

    # =========================
    # BOTÃO DOWNLOAD
    # =========================

    def clickBtn(self):

        link = self.linkInput.text().strip()

        # Validação link

        if not link:

            self.musicName.setText(
                "Digite um link válido"
            )

            return

        # Validação pasta

        if not self.folder:

            self.musicName.setText(
                "Escolha uma pasta"
            )

            return

        # Bloqueia botão

        self.downloadButton.setDisabled(True)

        # Zera barra

        self.barraDeProgresso.setValue(0)

        # Cria thread

        self.worker = DownloadThread(
            linkYT=link,
            folder=self.folder
        )

        # Conecta sinais

        self.worker.updateProgress.connect(
            self.updateProgress
        )

        self.worker.updateName.connect(
            self.updateMusicName
        )

        self.worker.finished.connect(
            self.downloadFinished
        )

        # Inicia thread

        self.worker.start()

    # =========================
    # ATUALIZA PROGRESSO
    # =========================

    def updateProgress(self, value):

        self.barraDeProgresso.setValue(
            value
        )

    # =========================
    # ATUALIZA TEXTO
    # =========================

    def updateMusicName(self, text):

        self.musicName.setText(text)

    # =========================
    # FINALIZA DOWNLOAD
    # =========================

    def downloadFinished(self):

        self.downloadButton.setDisabled(False)

        self.linkInput.clear()


# =========================
# THREAD DOWNLOAD
# =========================

class DownloadThread(QThread):

    finished = pyqtSignal()

    updateProgress = pyqtSignal(int)

    updateName = pyqtSignal(str)

    # -------------------------

    def __init__(self, linkYT, folder):

        super().__init__()

        self.link = linkYT

        self.folder = folder

    # =========================
    # RUN
    # =========================

    def run(self):

        try:

            # Playlist

            if "playlist" in self.link.lower():

                self.downloadPlaylist()

            # Vídeo único

            else:

                self.downloadVideo()

        except Exception as e:

            self.updateName.emit(
                f"Erro: {str(e)}"
            )

        finally:

            self.finished.emit()

    # =========================
    # PLAYLIST
    # =========================

    def downloadPlaylist(self):

        playlist = Playlist(self.link)

        for url in playlist.video_urls:

            try:

                yt = YouTube(
                    url,
                    on_progress_callback=self.on_progress
                )

                self.downloadAudio(yt)

            except Exception as e:

                self.updateName.emit(
                    f"Erro playlist: {str(e)}"
                )

    # =========================
    # VIDEO
    # =========================

    def downloadVideo(self):

        yt = YouTube(
            self.link,
            on_progress_callback=self.on_progress
        )

        self.downloadAudio(yt)

    # =========================
    # DOWNLOAD ÁUDIO
    # =========================

    def downloadAudio(self, yt):

        self.updateName.emit(
            f"Baixando: {yt.title}"
        )

        # Stream áudio

        stream = yt.streams.filter(
            only_audio=True
        ).first()

        # Download

        out_file = stream.download(
            output_path=self.folder
        )

        # Nome arquivo

        base, ext = os.path.splitext(
            out_file
        )

        mp3_file = base + ".mp3"

        # Conversão REAL mp3

        subprocess.run([
            "ffmpeg",
            "-y",
            "-i",
            out_file,
            mp3_file
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL)

        # Remove original

        if os.path.exists(out_file):

            os.remove(out_file)

        # Atualiza interface

        self.updateName.emit(
            f"Concluído: {yt.title}"
        )

    # =========================
    # PROGRESSO
    # =========================

    def on_progress(
        self,
        stream,
        chunk,
        bytes_remaining
    ):

        total_size = stream.filesize

        bytes_downloaded = (
            total_size - bytes_remaining
        )

        progress = int(
            bytes_downloaded /
            total_size * 100
        )

        self.updateProgress.emit(
            progress
        )


# =========================
# EXEC
# =========================

if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec_())