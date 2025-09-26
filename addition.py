

import ctypes
import win32gui
import win32process
import keyboard
from time import time, sleep

from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QDialog, QHBoxLayout, QPushButton
from PySide6.QtCore import QThread, Signal, QObject, Qt, QTimer
from PySide6.QtGui import QFont 


"""
class RestartDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Новый раунд?")
        self.setFixedSize(300, 120)
        
        layout = QVBoxLayout(self)
        label = QLabel("Хотите пройти ещё один раунд?")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        button_layout = QHBoxLayout()
        yes_btn = QPushButton("Да")
        no_btn = QPushButton("Нет")
        button_layout.addWidget(yes_btn)
        button_layout.addWidget(no_btn)
        layout.addLayout(button_layout)

        yes_btn.clicked.connect(self.accept)
        no_btn.clicked.connect(self.reject)

"""


class RestartDialog(QDialog):
    def __init__(self, ups_clock):
        super().__init__()
        self.ups_clock = ups_clock  # Сохраняем переданный UPS-счётчик

        self.setWindowTitle("Новый раунд?")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout(self)

        # Метка с UPS — крупным шрифтом
        
        if self.ups_clock >= 1:
            text = "Неплохо, есть ещё чему поучиться. \nСлов в сек.: "
        if self.ups_clock >= 3:
            text = "Уже лучше, ты делаешь успехи. \nСлов в сек.: " 
        if self.ups_clock >= 10:
            text = "Вау, ты уже быстр. Молодец. \nСлов в сек.: "
        if self.ups_clock >= 20:
            text = "Да ты монстр. Лютый писец. \nСлов в сек.: "
        if self.ups_clock >= 50:
            text = "А ты точно софтом не пользуешься? \nСлов в сек.: "
        if self.ups_clock >= 100:
            text = "Читер, софтюхер. БОТ. Пройди капчу. \nСлов в сек.: "
        if self.ups_clock >= 1000:
            text = "ЭЭЭЭ Слыш....да ты ох... \nСлов в сек.: "
        
        
        ups_label = QLabel(f"{text} {self.ups_clock}")
        ups_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ups_label.setWordWrap(True)
        ups_font = QFont()
        ups_font.setPointSize(14)  
        ups_font.setBold(True)
        ups_label.setFont(ups_font)
        layout.addWidget(ups_label)

        # Вопрос
        question_label = QLabel("Хочешь пройти ещё один раунд?")
        question_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(question_label)

        # Кнопки
        button_layout = QHBoxLayout()
        yes_btn = QPushButton("Да")
        no_btn = QPushButton("Нет")
        button_layout.addWidget(yes_btn)
        button_layout.addWidget(no_btn)
        layout.addLayout(button_layout)

        # Обработка нажатий
        yes_btn.clicked.connect(self.accept)
        no_btn.clicked.connect(self.reject)