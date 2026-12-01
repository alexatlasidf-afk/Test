import numpy as np
import matplotlib.pyplot as plt

from PySide6.QtWidgets import QApplication,QPushButton,QLabel, QWidget
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class Rolling_Dices(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Dice Rolling Distribution")
        self.setGeometry(350,100,800,500)
        self.setStyleSheet("background-color: rgb(4, 104, 36); ")
        
        self.dice_pic_list = [0,
           QPixmap("dice_1s.jpeg").scaled(85, 85),
           QPixmap("dice_2.jpeg").scaled(85, 85),
           QPixmap("dice_3.jpeg").scaled(85, 85),
           QPixmap("dice_4.jpeg").scaled(85, 85),
           QPixmap("dice_5.jpeg").scaled(85, 85),
           QPixmap("dice_6.jpeg").scaled(85, 85),
        ]

        self.throw_button = QPushButton("Throw the Dices",self)
        self.throw_button.setGeometry(75,50,160,40)
        self.throw_button.setStyleSheet("background-color: rgb(192,0,0); color: white; font-weight: bold;font-size: 15px")
        self.throw_button.clicked.connect(self.throw_dice)

        self.reset_button = QPushButton("Start Over",self)
        self.reset_button.setGeometry(75,100,160,40)
        self.reset_button.setStyleSheet("background-color: black; color: white; font-weight: bold; font-size: 15px")
        self.reset_button.clicked.connect(self.start_over)

        self.dice1_label = QLabel(self)
        self.dice1_label.setGeometry(60,170,85,85) 
        self.dice2_label = QLabel(self)
        self.dice2_label.setGeometry(165,170,85,85)

        self.bets_label = QLabel("No More\nBets!", self)
        self.bets_label.setGeometry(30, 300, 260, 100)
        self.bets_label.setStyleSheet("font-family: Impact; font-size: 32px; color: #ffd700; background-color: #000000; border: 3px solid #ffd700; border-radius: 15px;")
        self.bets_label.setAlignment(Qt.AlignCenter)

        self.dice1_label.setPixmap(self.dice_pic_list[1])
        self.dice2_label.setPixmap(self.dice_pic_list[1])

        self.sum_counter = [0,0,0,0,0,0,0,0,0,0,0,0,0]

        self.graph_label = QLabel(self)
        self.graph_label.setGeometry(300, 30, 470, 430)

        self.fig, self.ax = plt.subplots(1,1,figsize=(4.7, 4.3))
        self.draw_graph()


    def draw_graph(self):
        self.ax.clear()
        self.ax.bar(range(2, 13), self.sum_counter[2:], color="#ffd700")
        self.ax.set_xticks(range(2, 13))
        self.ax.set_ylim(0, max(self.sum_counter) + 5)
        self.ax.set_title("Dice Sum Distribution",fontsize=18, color="#c00000", fontweight="bold")
        self.ax.set_xlabel("Sum of Dice",fontsize=14, fontweight="bold")
        self.ax.set_ylabel("Frequency",fontsize=14, fontweight="bold")

        self.fig.savefig("graph.png", dpi=200)
        graph_pic = QPixmap("graph.png")
        graph_pic.setDevicePixelRatio(2)
        self.graph_label.setPixmap(graph_pic)
    
    def throw_dice(self):

        dice1 = np.random.randint(1,7)
        dice2 = np.random.randint(1,7)
        sum = dice1 + dice2

        self.dice1_label.setPixmap(self.dice_pic_list[dice1])
        self.dice2_label.setPixmap(self.dice_pic_list[dice2])
        self.sum_counter[sum] += 1

        self.draw_graph()

    def start_over(self):

        self.sum_counter = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        self.dice1_label.setPixmap(self.dice_pic_list[1])
        self.dice2_label.setPixmap(self.dice_pic_list[1])

        self.draw_graph()


if __name__ == "__main__":
  app = QApplication([])
  win = Rolling_Dices()
  win.show()
  app.exec()
