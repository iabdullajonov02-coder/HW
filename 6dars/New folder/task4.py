import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QLineEdit, QPushButton, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QGridLayout, QSizePolicy)


class Kalkulyator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("python")
        self.setFixedSize(280, 300)

        self.ekran = QLineEdit()
        self.ekran.setReadOnly(True)
        self.ekran.setAlignment(Qt.AlignRight)
        self.ekran.setFixedHeight(35)

        yuqori = QHBoxLayout()
        for matn in ("Back", "CE", "C"):
            yuqori.addWidget(self.tugma_yarat(matn, "red"))

        tor = QGridLayout()
        qatorlar = [
            ["7", "8", "9", "/", "√"],
            ["4", "5", "6", "*", "x²"],
            ["1", "2", "3", "-", "="],
            ["0", "+/-", ".", "+"],
        ]
        for i, qator in enumerate(qatorlar):
            for j, matn in enumerate(qator):
                if matn.isdigit():
                    rang = "blue"
                elif matn in ("/", "*", "-", "+", "="):
                    rang = "red"
                else:
                    rang = "black"
                tugma = self.tugma_yarat(matn, rang)
                if matn == "=":
                    tor.addWidget(tugma, i, j, 2, 1)  # 2 qatorni egallaydi
                else:
                    tor.addWidget(tugma, i, j)

        layout = QVBoxLayout()
        layout.addWidget(self.ekran)
        layout.addLayout(yuqori)
        layout.addSpacing(10)
        layout.addLayout(tor)
        self.setLayout(layout)

    def tugma_yarat(self, matn, rang):
        tugma = QPushButton(matn)
        tugma.setStyleSheet(f"color: {rang};")
        tugma.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        tugma.clicked.connect(lambda _, m=matn: self.bosildi(m))
        return tugma

    def bosildi(self, m):
        QMessageBox.warning(self, "Ogohlantirish", f"'{m}' tugmasini bosish mumkin emas!")


app = QApplication(sys.argv)
oyna = Kalkulyator()
oyna.show()
sys.exit(app.exec_())