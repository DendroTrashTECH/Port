


WINDOW_TITLE = "window_title"




import ctypes
import win32gui
import win32process
import keyboard
from time import time, sleep

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt, Signal, QTimer, QThread)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform, QGuiApplication)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLayout,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QVBoxLayout, QWidget, QDialog)
import sys

from addition import RestartDialog
from database import DatabaseManager

class TypingWorker(QObject):
    char_typed = Signal(str)
    finished = Signal()

    def __init__(self, parent : QWidget  = None ):
        super().__init__()
        self.running = True
        self.parent_wid = parent
        self.paused = False
  
       
         
    def handle_event(self, event):
        
        ALLOWED_PUNCTUATION = [',', '.', ' ', '/', '\\', '!', '?']
        if event.event_type == keyboard.KEY_DOWN:
            if event.name == "esc":
                if self.paused== True:
                    self.resume()
                    return
                elif self.paused == False:
                    self.pause()
                    self.finished.emit() # paused 
                    return
            if self.paused == True:
                return
            layout = self.get_current_layout()
            char = self.scan_code_to_char(event.scan_code, layout) 
            if char.isalpha() or char in ALLOWED_PUNCTUATION:
                self.char_typed.emit(char)               
     
    
    def get_current_layout(self):
        hwnd = win32gui.GetForegroundWindow()
        thread_id = win32process.GetWindowThreadProcessId(hwnd)[0]
        layout = ctypes.windll.user32.GetKeyboardLayout(thread_id)
        return layout

    def scan_code_to_char(self, scan_code, layout):
        state = (ctypes.c_ubyte * 256)()
        if keyboard.is_pressed('shift'):
            VK_SHIFT = 0x10
            state[VK_SHIFT] = 0x80

        vk = ctypes.windll.user32.MapVirtualKeyExW(scan_code, 3, layout)
        buff = ctypes.create_unicode_buffer(5)

        res = ctypes.windll.user32.ToUnicodeEx(
            vk, scan_code, state, buff, len(buff), 0, layout
        )
        return buff.value if res > 0 else ''

    def stop(self):
        self.running = False
        
    def pause(self):
        self.paused = True
        print("paused")
    
    def resume(self):
        self.paused = False
        print("resumed")
    
    def run(self):
        keyboard.hook(self.handle_event)
        while self.running:
            sleep(0.001)


class TypingTrainer(QWidget):
    def __init__(self, parent = None):
        super().__init__()
        self.parent_wid = parent
        self.target_text = self.parent_wid.getDBText() 
        self.word_position = 0
        self.word_counter = 0
        self.realtime_ups = 0
        self.type_is_running = False
        self.label = QLabel(self.target_text)
        f = QFont()
        f.setPointSize(14)
        
        palette = self.label.palette()
        palette.setColor(QPalette.WindowText, Qt.white)
        self.label.setPalette(palette)
        
        
        #self.label.setStyleSheet("color: white;")
        self.label.setFont(f)
        self.text = self.label.text() 
        self.text_final_position = len(self.text) -1
        
        self.label.setFont(QFont('Times New Roman',15))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setWordWrap(True)
        self.label.setMargin(0)
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)
        self.init_typing_worker()
        self.ups_timer = QTimer(self)
        self.ups_timer.timeout.connect(self.update_ups)
        self.ups_timer.start(100)  # every 100 ms
    
    
    def update_ups(self):
        if not self.type_is_running:
            return  
        time_used = time() - self.start_time
        if time_used > 0:
            self.realtime_ups = "{:.2f}".format(self.word_position / time_used)
            self.parent_wid.write_ups(self.realtime_ups)
    
    
    def init_typing_worker(self):
        self.thread1 = QThread()
        self.worker = TypingWorker(self)
        self.worker.moveToThread(self.thread1)

        self.thread1.started.connect(self.worker.run)
        self.worker.char_typed.connect(self.on_char_typed)
        self.worker.finished.connect(self.thread1.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread1.finished.connect(self.thread1.deleteLater)

        self.thread1.start()


    def on_char_typed(self, char):
        if self.word_position == 0: # if we started then time is ready to start
            self.start_time = time()
            self.type_is_running = True
        if self.word_position == self.text_final_position:
            self.ask_if_want_to_restart()
        if self.text[self.word_position] == char:
            before = self.text[:self.word_position]
            colored = self.text[self.word_position]
            after = self.text[self.word_position+1:]
            new_text = f"<span style='color: rgb(80, 250, 123);'>{before}{colored}</span>{after}"
            #new_text = f"<span style='color: green;'>{before}{colored}</span>{after}"
            self.label.setText(new_text)
            self.word_counter +=1
            self.word_position += 1
            
            time_used = time() - self.start_time # realtime ups process
            self.realtime_ups = "{:.2f}".format(self.word_position / time_used)
            self.parent_wid.write_ups(self.realtime_ups)
   
    
    def closeEvent(self, event): # safe thread kill
        if hasattr(self, 'worker'):
            self.worker.stop()
        if hasattr(self, 'thread'):
            self.thread1.quit()
            self.thread1.wait()  
        event.accept()

    
    def run_restart(self):
        new_text = self.parent_wid.getDBText()
        self.target_text = new_text
        self.word_position = 0
        self.word_counter = 0 
        self.realtime_ups = 0
        self.type_is_running = False
        self.label.setText(new_text)
        self.text = self.label.text() # change it to read before the run loop
        self.text_final_position = len(self.text) -1
        self.parent_wid.write_ups("Текст переписан")
    
    
    def ask_if_want_to_restart(self):
        self.parent_wid.write_ups(self.realtime_ups)
        self.type_is_running = False
        dialog = RestartDialog(float(self.realtime_ups))
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.run_restart()
        else:
            self.parent_wid.hide()
            self.parent_wid.parent_menu.show()
        
    
    def on_destroy(self):
        print(self.realtime_ups)
      

class MainWindowClass(QMainWindow):
    def __init__(self, parent_menu = None):
        super().__init__()
        self.parent_menu = parent_menu
        self.database()
        self.initUI()
    
    def database(self):
        self.db = DatabaseManager(dbname='PPS',
                                user='postgres',
                                password='238598',
                                host='localhost',  
                                port='5432')
    
    
    def getDBText(self):
        return self.db.get_random_text()
        
    
    
    def initUI(self):
        if not self.objectName():
            self.setObjectName(u"MainWindow")
        self.resize(1064, 600)
        self.centralwidget = QWidget(self)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btn_widget = QWidget(self.centralwidget)
        self.btn_widget.setObjectName(u"btn_widget")
        self.btn_widget.setMinimumSize(QSize(75, 0))
        self.btn_widget.setMaximumSize(QSize(50, 16777215))
        self.verticalLayout = QVBoxLayout(self.btn_widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer_2 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.new_game_btn = QPushButton(self.btn_widget)
        self.new_game_btn.setObjectName(u"new_game_btn")
        self.new_game_btn.setMinimumSize(QSize(50, 50))
        self.new_game_btn.setMaximumSize(QSize(50, 50))

        self.verticalLayout.addWidget(self.new_game_btn)

        self.pref_btn = QPushButton(self.btn_widget)
        self.pref_btn.setObjectName(u"pref_btn")
        self.pref_btn.setMinimumSize(QSize(50, 50))
        self.pref_btn.setMaximumSize(QSize(50, 50))

        self.verticalLayout.addWidget(self.pref_btn)

        self.setting_btn = QPushButton(self.btn_widget)
        self.setting_btn.setObjectName(u"setting_btn")
        self.setting_btn.setMinimumSize(QSize(50, 50))
        self.setting_btn.setMaximumSize(QSize(50, 50))

        self.verticalLayout.addWidget(self.setting_btn)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.horizontalLayout.addWidget(self.btn_widget)

        self.acting_widget = QWidget(self.centralwidget)
        self.acting_widget.setObjectName(u"acting_widget")
        self.verticalLayout_2 = QVBoxLayout(self.acting_widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.acting_label = QLabel(self.acting_widget)
        
        self.acting_label = TypingTrainer(self)
        
        
        self.acting_label.setObjectName(u"acting_label")
        #self.acting_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        #self.acting_label.setWordWrap(False)
        #self.acting_label.setMargin(0)

        self.verticalLayout_2.addWidget(self.acting_label)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.left_ups_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.left_ups_spacer)

        self.ups_label = QLabel(self.acting_widget)
        self.ups_label.setObjectName(u"ups_label")
        self.ups_label.setMinimumSize(QSize(300, 100))
        self.ups_label.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.ups_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        palette = self.ups_label.palette()
        palette.setColor(QPalette.WindowText, Qt.white)
        self.ups_label.setPalette(palette)

        self.horizontalLayout_3.addWidget(self.ups_label)

        self.right_ups_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.right_ups_spacer)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.left_btn_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.left_btn_spacer)

        #self.playpause_btn = QPushButton(self.acting_widget)
        #self.playpause_btn.setObjectName(u"playpause_btn")
        #self.playpause_btn.setMinimumSize(QSize(100, 70))
        #self.playpause_btn.setSizeIncrement(QSize(0, 0))

        #self.horizontalLayout_2.addWidget(self.playpause_btn)

        #self.stop_btn = QPushButton(self.acting_widget)
        #self.stop_btn.setObjectName(u"stop_btn")
        #self.stop_btn.setMinimumSize(QSize(100, 70))

        #self.horizontalLayout_2.addWidget(self.stop_btn)

        self.reset_btn = QPushButton(self.acting_widget)
        self.reset_btn.setObjectName(u"reset_btn")
        self.reset_btn.setMinimumSize(QSize(100, 70))

        self.horizontalLayout_2.addWidget(self.reset_btn)

        self.right_btn_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.right_btn_spacer)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.horizontalLayout.addWidget(self.acting_widget)

        self.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(self)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1064, 22))
        self.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(self)
        self.statusbar.setObjectName(u"statusbar")
        self.setStatusBar(self.statusbar)
        
        

        self.retranslateUi(self)

        QMetaObject.connectSlotsByName(self)
        self.customUI()
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.new_game_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pref_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.setting_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        #self.acting_label.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.ups_label.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        #self.playpause_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        #self.stop_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        #self.reset_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
    # retranslateUi

    def customUI(self):
        self.btn_widget.setStyleSheet("background-color: rgb(98, 114, 164);")
        self.new_game_btn.setStyleSheet("""background-color: rgb(248, 248, 242); 
                                        border: 2px solid #555;
                                        border-radius: 20px;""")
        self.pref_btn.setStyleSheet("""background-color: rgb(248, 248, 242); 
                                        border: 2px solid #555;
                                        border-radius: 20px;""")
        self.setting_btn.setStyleSheet("""background-color: rgb(248, 248, 242); 
                                        border: 2px solid #555;
                                        border-radius: 20px;""")
        self.acting_label.label.setStyleSheet("""background-color: rgb(98,114,164);""")
        self.ups_label.setStyleSheet("""background-color: rgb(98,114,164);""")
        
        f = QFont()
        f.setPointSize(16)
        self.ups_label.setFont(f)
        
        
        #self.playpause_btn.setIcon(QIcon('icons/play.png'))
        #self.stop_btn.setIcon(QIcon('icons/stop.png'))
        self.reset_btn.setIcon(QIcon('icons/reset.png'))
        
        
        self.reset_btn.setAutoDefault(False)
        self.reset_btn.setDefault(False)
        
        
        #self.playpause_btn.setIconSize(self.playpause_btn.size())
        #self.stop_btn.setIconSize(self.stop_btn.size())
        self.reset_btn.setIconSize(self.reset_btn.size())
        #self.playpause_btn.setStyleSheet("background-color: rgb(255, 255, 255); border: 0px solid #555; border-radius: 20px;")
        #self.stop_btn.setStyleSheet("background-color: rgb(255, 255, 255); border: 0px solid #555; border-radius: 20px;")
        self.reset_btn.setStyleSheet("background-color: rgb(255, 255, 255); border: 0px solid #555; border-radius: 20px;")
        
        
        #self.playpause_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        #self.stop_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.reset_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        
        
        #self.playpause_btn.pressed.connect(self.run_pause_btn)
        #self.stop_btn.pressed.connect(self.stoped_btn)
        self.reset_btn.pressed.connect(self.restart_btn)
        
    def write_ups(self, ups= None):
        self.ups_label.setText(ups) 
     
    def run(self):
        self.show()
    
    def update(self):
        pass
        
    def run_pause_btn(self): 
        if self.acting_label.type_is_running:
            self.acting_label.worker.pause()
            self.acting_label.type_is_running = False
        else:
            self.acting_label.worker.resume()
            self.acting_label.type_is_running = True
    
    def stoped_btn(self):
        print("Stop pressed")   
    
    def restart_btn(self):
        self.acting_label.run_restart()
    
    
    def hide_window(self):
        self.hide()
        
        
    
class App(QApplication):
    def __init__(self):
        return super().__init__()
    
    def run(self):
        sys.exit(self.exec())
        

class MainMenuWindow(QWidget):
    def __init__(self, parent_wid = None):
        super().__init__()
        
        self.parent_wid = parent_wid
        self.setWindowTitle("Главное меню")
        self.setFixedSize(400, 300)

        self.layout = QVBoxLayout(self)
        self.setLayout(self.layout)

        self.title_label = QLabel("Тренажёр печати", self)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold;")

        self.start_button = QPushButton("Начать игру", self)
        self.exit_button = QPushButton("Выход", self)

        self.layout.addWidget(self.title_label)
        self.layout.addStretch()
        self.layout.addWidget(self.start_button)
        self.layout.addWidget(self.exit_button)
        self.layout.addStretch()

        self.start_button.clicked.connect(self.start_game)
        self.exit_button.clicked.connect(QApplication.quit)

        self.main_window = None

    def start_game(self):
        if not self.main_window:
            self.main_window = MainWindowClass(parent_menu=self)
            
        if self.main_window.isHidden():
            self.main_window.show()
            self.main_window.restart_btn()
        else:
            self.hide()
        
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    menu = MainMenuWindow()
    menu.show()
    sys.exit(app.exec())
    