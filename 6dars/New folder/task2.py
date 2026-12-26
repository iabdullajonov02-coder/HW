import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout


class Oyna(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Juft sonlarni chiqarish")
        self.resize(430, 230)

        self.kiritish = QLineEdit()
        self.kiritish.setPlaceholderText("Sonlarni probel bilan kiriting")
        self.tugma = QPushButton("Juft sonlarni chiqarish")
        self.natija = QLabel()
        self.natija.setAlignment(Qt.AlignCenter)
        self.natija.setWordWrap(True)

        layout = QVBoxLayout()
        layout.addWidget(self.kiritish)
        layout.addWidget(self.tugma)
        layout.addWidget(self.natija)
        self.setLayout(layout)

        self.tugma.clicked.connect(self.chiqarish)

    def chiqarish(self):
        try:
            sonlar = [int(s) for s in self.kiritish.text().split()]
        except ValueError:
            self.natija.setText("Faqat butun sonlar kiriting!")
            return
        juftlar = [str(s) for s in sonlar if s % 2 == 0]
        self.natija.setText(" ".join(juftlar) if juftlar else "Juft son yo'q")


app = QApplication(sys.argv)
oyna = Oyna()
oyna.show()
sys.exit(app.exec_())