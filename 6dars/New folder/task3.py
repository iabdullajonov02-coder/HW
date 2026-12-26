import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTextEdit, QPushButton, QLabel, QVBoxLayout


class Oyna(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Matn tahlil dasturi")
        self.resize(380, 340)

        self.matn = QTextEdit()
        self.matn.setPlaceholderText("Matn kiriting")
        self.natija = QLabel("So'zlar soni: 0\nHarflar soni: 0\nBelgilar soni: 0")
        self.tugma = QPushButton("Hisobla")

        layout = QVBoxLayout()
        layout.addWidget(self.matn)
        layout.addWidget(self.natija)
        layout.addWidget(self.tugma)
        self.setLayout(layout)

        self.tugma.clicked.connect(self.hisobla)

    def hisobla(self):
        matn = self.matn.toPlainText()
        sozlar = len(matn.split())
        harflar = sum(belgi.isalpha() for belgi in matn)
        belgilar = len(matn)  # probel va tinish belgilari ham kiradi
        self.natija.setText(
            f"So'zlar soni: {sozlar}\nHarflar soni: {harflar}\nBelgilar soni: {belgilar}"
        )


app = QApplication(sys.argv)
oyna = Oyna()
oyna.show()
sys.exit(app.exec_())