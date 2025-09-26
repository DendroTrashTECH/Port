
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLayout,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1064, 600)
        self.centralwidget = QWidget(MainWindow)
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
        self.acting_label.setObjectName(u"acting_label")
        self.acting_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.acting_label.setWordWrap(False)
        self.acting_label.setMargin(0)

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

        self.horizontalLayout_3.addWidget(self.ups_label)

        self.right_ups_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.right_ups_spacer)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.left_btn_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.left_btn_spacer)

        self.playpause_btn = QPushButton(self.acting_widget)
        self.playpause_btn.setObjectName(u"playpause_btn")
        self.playpause_btn.setMinimumSize(QSize(100, 70))
        self.playpause_btn.setSizeIncrement(QSize(0, 0))

        self.horizontalLayout_2.addWidget(self.playpause_btn)

        self.stop_btn = QPushButton(self.acting_widget)
        self.stop_btn.setObjectName(u"stop_btn")
        self.stop_btn.setMinimumSize(QSize(100, 70))

        self.horizontalLayout_2.addWidget(self.stop_btn)

        self.reset_btn = QPushButton(self.acting_widget)
        self.reset_btn.setObjectName(u"reset_btn")
        self.reset_btn.setMinimumSize(QSize(100, 70))

        self.horizontalLayout_2.addWidget(self.reset_btn)

        self.right_btn_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.right_btn_spacer)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.horizontalLayout.addWidget(self.acting_widget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1064, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.new_game_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pref_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.setting_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.acting_label.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.ups_label.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.playpause_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.stop_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.reset_btn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
    # retranslateUi

