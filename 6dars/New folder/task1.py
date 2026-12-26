import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout


class Oyna(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kvadrat chizish")
        self.resize(320, 320)

        self.kiritish = QLineEdit()
        self.kiritish.setPlaceholderText("Son kiriting")
        self.tugma = QPushButton("Chizish")
        self.natija = QLabel()
        self.natija.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout()
        layout.addWidget(self.kiritish)
        layout.addWidget(self.tugma)
        layout.addWidget(self.natija)
        self.setLayout(layout)

        self.tugma.clicked.connect(self.chizish)

    def chizish(self):
        try:
            n = int(self.kiritish.text())
        except ValueError:
            self.natija.setText("Butun son kiriting!")
            return
        if not 1 <= n <= 30:
            self.natija.setText("1 dan 30 gacha son kiriting!")
            return
        qator = " ".join("*" * n)
        self.natija.setText("\n".join([qator] * n))


app = QApplication(sys.argv)
oyna = Oyna()
oyna.show()
sys.exit(app.exec_())