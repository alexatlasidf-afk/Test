import numpy as np
import matplotlib.pyplot as plt

from PySide6.QtWidgets import QApplication,QPushButton,QLabel, QWidget
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class Rolling_Dices(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Dice Rolling Distribution")
        self.setGeometry(300,50,1000,600)

        self.dice_pic_list = [0,
           QPixmap("dice_1s.jpeg").scaled(85, 85),
           QPixmap("dice_2.jpeg").scaled(85, 85),
           QPixmap("dice_3.jpeg").scaled(85, 85),
           QPixmap("dice_4.jpeg").scaled(85, 85),
           QPixmap("dice_5.jpeg").scaled(85, 85),
           QPixmap("dice_6.jpeg").scaled(85, 85),
        ]

        self.throw_button = QPushButton("Throw the Dices",self)
        self.throw_button.setGeometry(50,50,50,20)


        self.reset_button = QPushButton("Start Over",self)
        self.reset_button.setGeometry(50,80,50,20)

        self.dice1_label = QLabel(self)
        self.dice1_label.setGeometry(100,200,85,85)
        self.dice2_label = QLabel(self)
        self.dice2_label.setGeometry(200,200,85,85)

        self.dice1_label.setPixmap(self.dice_pic_list[1])
        self.dice2_label.setPixmap(self.dice_pic_list[1])



if __name__ == "__main__":
  app = QApplication([])
  win = Rolling_Dices()
  win.show()
  app.exec()
