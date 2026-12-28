import sys
import json
from pathlib import Path

from PyQt5.QtCore import QRegExp
from PyQt5.QtGui import QRegExpValidator
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QComboBox,
                             QPushButton, QGridLayout, QMessageBox)

FAYL = Path(__file__).parent / "data" / "rates.json"


class Konvertor(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Valyuta konvertatsiya dasturi")
        self.resize(430, 300)
        self.kurslar = {}

        self.miqdor = QLineEdit()
        self.miqdor.setValidator(QRegExpValidator(QRegExp(r"\d*[.,]?\d*")))
        self.valyuta = QComboBox()
        self.tugma = QPushButton("O‘gir")
        self.natija = QLabel("Natija:")

        grid = QGridLayout()
        grid.setContentsMargins(30, 20, 30, 20)
        grid.setVerticalSpacing(20)
        grid.addWidget(QLabel("So‘m miqdorini kiriting:"), 0, 0)
        grid.addWidget(self.miqdor, 0, 1)
        grid.addWidget(QLabel("Valyutani tanlang:"), 1, 0)
        grid.addWidget(self.valyuta, 1, 1)
        grid.addWidget(self.tugma, 2, 1)
        grid.addWidget(self.natija, 3, 0, 1, 2)
        grid.setRowStretch(4, 1)
        self.setLayout(grid)

        self.tugma.clicked.connect(self.ogirish)
        self.miqdor.returnPressed.connect(self.ogirish)
        self.kurslarni_oqish()

    def kurslarni_oqish(self):
        if not FAYL.exists():                      # fayl bor-yo'qligini tekshiradi
            self.tugma.setEnabled(False)
            QMessageBox.critical(self, "Xatolik", "rates.json fayli topilmadi!")
            return
        with open(FAYL, encoding="utf-8") as f:
            malumot = json.load(f)
        for v in malumot["valyutalar"]:
            self.kurslar[v["kod"]] = v["kurs"]
        self.valyuta.addItems(self.kurslar.keys())

    def ogirish(self):
        if not self.kurslar:
            return
        matn = self.miqdor.text().replace(",", ".")
        if matn == "" or matn == ".":              # try o'rniga shu tekshiruv
            QMessageBox.warning(self, "Xatolik", "Miqdorni raqam bilan kiriting!")
            return
        som = float(matn)
        if som <= 0:
            QMessageBox.warning(self, "Xatolik", "Miqdor 0 dan katta bo‘lishi kerak!")
            return
        kod = self.valyuta.currentText()
        javob = som / self.kurslar[kod]
        self.natija.setText(f"Natija: {som} so‘m = {javob:.2f} {kod}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    oyna = Konvertor()
    oyna.show()
    sys.exit(app.exec_())
