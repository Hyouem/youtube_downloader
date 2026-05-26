import os
import sys

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QCursor


class Ui_MainWindow(object):

    def setupUi(self, MainWindow):

        MainWindow.setObjectName("YT-Downloader")

        MainWindow.resize(641, 312)

        self.centralwidget = QtWidgets.QWidget(MainWindow)

        self.centralwidget.setObjectName(
            "centralwidget"
        )

        # =========================
        # BACKGROUND
        # =========================

        self.label = QtWidgets.QLabel(
            self.centralwidget
        )

        self.label.setGeometry(
            QtCore.QRect(0, 0, 641, 321)
        )

        self.label.setText("")

        backgroundImage = self.imagePath(
            "assets\\zaytomd1c2e91.png"
        )

        self.label.setPixmap(
            QtGui.QPixmap(backgroundImage)
        )

        self.label.setScaledContents(True)

        self.label.setObjectName("label")

        # =========================
        # FRAME
        # =========================

        self.frame = QtWidgets.QFrame(
            self.centralwidget
        )

        self.frame.setGeometry(
            QtCore.QRect(0, 0, 641, 321)
        )

        self.frame.setFrameShape(
            QtWidgets.QFrame.StyledPanel
        )

        self.frame.setFrameShadow(
            QtWidgets.QFrame.Raised
        )

        self.frame.setObjectName("frame")

        # =========================
        # TEXTO TOPO
        # =========================

        self.textUpDownload = QtWidgets.QLabel(
            self.frame
        )

        self.textUpDownload.setGeometry(
            QtCore.QRect(150, 20, 341, 21)
        )

        self.textUpDownload.setStyleSheet("""
            color: white;
            font-size: 16px;
        """)

        self.textUpDownload.setAlignment(
            QtCore.Qt.AlignCenter
        )

        # =========================
        # INPUT LINK
        # =========================

        self.linkInput = QtWidgets.QLineEdit(
            self.frame
        )

        self.linkInput.setGeometry(
            QtCore.QRect(80, 50, 481, 31)
        )

        self.linkInput.setStyleSheet("""
            font-size: 15px;
        """)

        # =========================
        # BOTÃO DOWNLOAD
        # =========================

        self.downloadButton = QtWidgets.QPushButton(
            self.frame
        )

        self.downloadButton.setGeometry(
            QtCore.QRect(280, 200, 75, 23)
        )

        self.downloadButton.setStyleSheet("""
            color: black;
        """)

        self.downloadButton.setCursor(
            QCursor(Qt.PointingHandCursor)
        )

        # =========================
        # PROGRESS BAR
        # =========================

        self.barraDeProgresso = QtWidgets.QProgressBar(
            self.frame
        )

        self.barraDeProgresso.setGeometry(
            QtCore.QRect(80, 240, 515, 31)
        )

        self.barraDeProgresso.setValue(0)

        self.barraDeProgresso.setStyleSheet("""
            color: white;
        """)

        # =========================
        # TEXTO MÚSICA
        # =========================

        self.musicName = QtWidgets.QLabel(
            self.frame
        )

        self.musicName.setGeometry(
            QtCore.QRect(80, 270, 481, 41)
        )

        self.musicName.setStyleSheet("""
            font-size: 20px;
            color: white;
        """)

        self.musicName.setText("")

        self.musicName.setAlignment(
            QtCore.Qt.AlignCenter
        )

        # =========================
        # BOTÃO MINIMIZAR
        # =========================

        self.minimizerButton = QtWidgets.QLabel(
            self.frame
        )

        self.minimizerButton.setGeometry(
            QtCore.QRect(572, 1, 30, 31)
        )

        self.minimizerButton.setText("")

        minimizer = self.imagePath(
            "assets\\minimize-button.png"
        )

        self.minimizerButton.setPixmap(
            QtGui.QPixmap(minimizer)
        )

        self.minimizerButton.setScaledContents(
            True
        )

        # =========================
        # ÁREA CLICK MINIMIZAR
        # =========================

        self.minimizerClickAction = (
            QtWidgets.QPushButton(self.frame)
        )

        self.minimizerClickAction.setGeometry(
            QtCore.QRect(572, 1, 30, 31)
        )

        self.minimizerClickAction.setStyleSheet("""
            background-color: transparent;
        """)

        self.minimizerClickAction.setCursor(
            QCursor(Qt.PointingHandCursor)
        )

        # =========================
        # BOTÃO FECHAR
        # =========================

        self.closeButton = QtWidgets.QLabel(
            self.frame
        )

        self.closeButton.setGeometry(
            QtCore.QRect(610, 0, 31, 31)
        )

        self.closeButton.setText("")

        closeB = self.imagePath(
            "assets\\closebutton.png"
        )

        self.closeButton.setPixmap(
            QtGui.QPixmap(closeB)
        )

        self.closeButton.setScaledContents(True)

        # =========================
        # ÁREA CLICK FECHAR
        # =========================

        self.closeClickAction = (
            QtWidgets.QPushButton(self.frame)
        )

        self.closeClickAction.setGeometry(
            QtCore.QRect(610, 0, 31, 31)
        )

        self.closeClickAction.setStyleSheet("""
            background-color: transparent;
        """)

        self.closeClickAction.setCursor(
            QCursor(Qt.PointingHandCursor)
        )

        # =========================
        # TEXTO PASTA
        # =========================

        self.saveText = QtWidgets.QLabel(
            self.frame
        )

        self.saveText.setGeometry(
            QtCore.QRect(0, 100, 641, 31)
        )

        self.saveText.setStyleSheet("""
            font-size: 16px;
            color: white;
        """)

        self.saveText.setAlignment(
            QtCore.Qt.AlignCenter
        )

        # =========================
        # INPUT PASTA
        # =========================

        self.diretorioInput = QtWidgets.QLineEdit(
            self.frame
        )

        self.diretorioInput.setGeometry(
            QtCore.QRect(140, 140, 331, 21)
        )

        # =========================
        # BOTÃO PASTA
        # =========================

        self.pastaButton = QtWidgets.QPushButton(
            self.frame
        )

        self.pastaButton.setGeometry(
            QtCore.QRect(475, 140, 61, 21)
        )

        MainWindow.setCentralWidget(
            self.centralwidget
        )

        self.retranslateUi(MainWindow)

        QtCore.QMetaObject.connectSlotsByName(
            MainWindow
        )

    # =========================
    # TEXTOS
    # =========================

    def retranslateUi(self, MainWindow):

        _translate = QtCore.QCoreApplication.translate

        MainWindow.setWindowTitle(
            _translate(
                "YT-Downloader",
                "YT-Downloader"
            )
        )

        self.textUpDownload.setText(
            _translate(
                "MainWindow",
                "Digite abaixo o link da música"
            )
        )

        self.downloadButton.setText(
            _translate(
                "MainWindow",
                "Baixar"
            )
        )

        self.saveText.setText(
            _translate(
                "MainWindow",
                "Escolha onde deseja salvar"
            )
        )

        self.pastaButton.setText(
            _translate(
                "MainWindow",
                "Pasta"
            )
        )

    # =========================
    # CAMINHO IMAGEM
    # =========================

    def imagePath(self, relative):

        try:

            base_path = sys._MEIPASS

        except Exception:

            base_path = os.path.abspath(".")

        return os.path.join(
            base_path,
            relative
        )