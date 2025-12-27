# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_year_boss_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QGroupBox,
    QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QMainWindow, QPushButton, QScrollArea, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_NewYearBossWindow(object):
    def setupUi(self, NewYearBossWindow):
        if not NewYearBossWindow.objectName():
            NewYearBossWindow.setObjectName(u"NewYearBossWindow")
        NewYearBossWindow.resize(800, 674)
        self.central_widget = QWidget(NewYearBossWindow)
        self.central_widget.setObjectName(u"central_widget")
        self.gridLayout = QGridLayout(self.central_widget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.group_new_year_timer = QGroupBox(self.central_widget)
        self.group_new_year_timer.setObjectName(u"group_new_year_timer")
        self.group_new_year_timer.setMinimumSize(QSize(0, 140))
        self.verticalLayout_2 = QVBoxLayout(self.group_new_year_timer)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_new_year_timer_header = QLabel(self.group_new_year_timer)
        self.label_new_year_timer_header.setObjectName(u"label_new_year_timer_header")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_new_year_timer_header.sizePolicy().hasHeightForWidth())
        self.label_new_year_timer_header.setSizePolicy(sizePolicy)
        font = QFont()
        font.setPointSize(14)
        self.label_new_year_timer_header.setFont(font)
        self.label_new_year_timer_header.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_new_year_timer_header)

        self.label_new_year_timer = QLabel(self.group_new_year_timer)
        self.label_new_year_timer.setObjectName(u"label_new_year_timer")
        font1 = QFont()
        font1.setPointSize(36)
        font1.setBold(True)
        self.label_new_year_timer.setFont(font1)
        self.label_new_year_timer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_new_year_timer)


        self.gridLayout.addWidget(self.group_new_year_timer, 0, 0, 1, 2)

        self.group_toy_generator = QGroupBox(self.central_widget)
        self.group_toy_generator.setObjectName(u"group_toy_generator")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.group_toy_generator.sizePolicy().hasHeightForWidth())
        self.group_toy_generator.setSizePolicy(sizePolicy1)
        self.group_toy_generator.setFont(font)
        self.verticalLayout_3 = QVBoxLayout(self.group_toy_generator)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.button_open_toys_file = QPushButton(self.group_toy_generator)
        self.button_open_toys_file.setObjectName(u"button_open_toys_file")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.button_open_toys_file.sizePolicy().hasHeightForWidth())
        self.button_open_toys_file.setSizePolicy(sizePolicy2)
        self.button_open_toys_file.setMinimumSize(QSize(0, 36))

        self.verticalLayout_3.addWidget(self.button_open_toys_file)

        self.label_spacer = QLabel(self.group_toy_generator)
        self.label_spacer.setObjectName(u"label_spacer")
        sizePolicy.setHeightForWidth(self.label_spacer.sizePolicy().hasHeightForWidth())
        self.label_spacer.setSizePolicy(sizePolicy)
        self.label_spacer.setMinimumSize(QSize(0, 36))

        self.verticalLayout_3.addWidget(self.label_spacer)

        self.edit_toy_name = QLineEdit(self.group_toy_generator)
        self.edit_toy_name.setObjectName(u"edit_toy_name")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.edit_toy_name.sizePolicy().hasHeightForWidth())
        self.edit_toy_name.setSizePolicy(sizePolicy3)
        self.edit_toy_name.setMinimumSize(QSize(0, 36))

        self.verticalLayout_3.addWidget(self.edit_toy_name)

        self.edit_toy_count = QLineEdit(self.group_toy_generator)
        self.edit_toy_count.setObjectName(u"edit_toy_count")
        sizePolicy3.setHeightForWidth(self.edit_toy_count.sizePolicy().hasHeightForWidth())
        self.edit_toy_count.setSizePolicy(sizePolicy3)
        self.edit_toy_count.setMinimumSize(QSize(0, 36))

        self.verticalLayout_3.addWidget(self.edit_toy_count)

        self.button_add_toy = QPushButton(self.group_toy_generator)
        self.button_add_toy.setObjectName(u"button_add_toy")
        sizePolicy2.setHeightForWidth(self.button_add_toy.sizePolicy().hasHeightForWidth())
        self.button_add_toy.setSizePolicy(sizePolicy2)

        self.verticalLayout_3.addWidget(self.button_add_toy)


        self.gridLayout.addWidget(self.group_toy_generator, 1, 1, 1, 1)

        self.group_snowflake_generator = QGroupBox(self.central_widget)
        self.group_snowflake_generator.setObjectName(u"group_snowflake_generator")
        sizePolicy1.setHeightForWidth(self.group_snowflake_generator.sizePolicy().hasHeightForWidth())
        self.group_snowflake_generator.setSizePolicy(sizePolicy1)
        self.group_snowflake_generator.setFont(font)
        self.verticalLayout = QVBoxLayout(self.group_snowflake_generator)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_snowflakes_per_second_header = QLabel(self.group_snowflake_generator)
        self.label_snowflakes_per_second_header.setObjectName(u"label_snowflakes_per_second_header")
        sizePolicy.setHeightForWidth(self.label_snowflakes_per_second_header.sizePolicy().hasHeightForWidth())
        self.label_snowflakes_per_second_header.setSizePolicy(sizePolicy)
        self.label_snowflakes_per_second_header.setMinimumSize(QSize(0, 36))
        self.label_snowflakes_per_second_header.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.verticalLayout.addWidget(self.label_snowflakes_per_second_header)

        self.label_snowflakes_per_second = QLabel(self.group_snowflake_generator)
        self.label_snowflakes_per_second.setObjectName(u"label_snowflakes_per_second")
        sizePolicy.setHeightForWidth(self.label_snowflakes_per_second.sizePolicy().hasHeightForWidth())
        self.label_snowflakes_per_second.setSizePolicy(sizePolicy)
        self.label_snowflakes_per_second.setMinimumSize(QSize(0, 36))
        self.label_snowflakes_per_second.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.verticalLayout.addWidget(self.label_snowflakes_per_second)

        self.edit_snowflakes = QLineEdit(self.group_snowflake_generator)
        self.edit_snowflakes.setObjectName(u"edit_snowflakes")
        sizePolicy3.setHeightForWidth(self.edit_snowflakes.sizePolicy().hasHeightForWidth())
        self.edit_snowflakes.setSizePolicy(sizePolicy3)
        self.edit_snowflakes.setMinimumSize(QSize(0, 36))

        self.verticalLayout.addWidget(self.edit_snowflakes)

        self.button_add_snowflakes = QPushButton(self.group_snowflake_generator)
        self.button_add_snowflakes.setObjectName(u"button_add_snowflakes")
        sizePolicy2.setHeightForWidth(self.button_add_snowflakes.sizePolicy().hasHeightForWidth())
        self.button_add_snowflakes.setSizePolicy(sizePolicy2)

        self.verticalLayout.addWidget(self.button_add_snowflakes)

        self.button_remove_snowflakes = QPushButton(self.group_snowflake_generator)
        self.button_remove_snowflakes.setObjectName(u"button_remove_snowflakes")
        sizePolicy2.setHeightForWidth(self.button_remove_snowflakes.sizePolicy().hasHeightForWidth())
        self.button_remove_snowflakes.setSizePolicy(sizePolicy2)

        self.verticalLayout.addWidget(self.button_remove_snowflakes)


        self.gridLayout.addWidget(self.group_snowflake_generator, 1, 0, 1, 1)

        self.group_bad_kids = QGroupBox(self.central_widget)
        self.group_bad_kids.setObjectName(u"group_bad_kids")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.group_bad_kids.sizePolicy().hasHeightForWidth())
        self.group_bad_kids.setSizePolicy(sizePolicy4)
        self.group_bad_kids.setFont(font)
        self.verticalLayout_6 = QVBoxLayout(self.group_bad_kids)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.list_bad_kids = QListWidget(self.group_bad_kids)
        self.list_bad_kids.setObjectName(u"list_bad_kids")
        self.list_bad_kids.setMinimumSize(QSize(0, 120))

        self.verticalLayout_6.addWidget(self.list_bad_kids)

        self.edit_bad_kid = QLineEdit(self.group_bad_kids)
        self.edit_bad_kid.setObjectName(u"edit_bad_kid")
        sizePolicy3.setHeightForWidth(self.edit_bad_kid.sizePolicy().hasHeightForWidth())
        self.edit_bad_kid.setSizePolicy(sizePolicy3)
        self.edit_bad_kid.setMinimumSize(QSize(0, 36))

        self.verticalLayout_6.addWidget(self.edit_bad_kid)

        self.button_add_bad_kid = QPushButton(self.group_bad_kids)
        self.button_add_bad_kid.setObjectName(u"button_add_bad_kid")
        sizePolicy2.setHeightForWidth(self.button_add_bad_kid.sizePolicy().hasHeightForWidth())
        self.button_add_bad_kid.setSizePolicy(sizePolicy2)

        self.verticalLayout_6.addWidget(self.button_add_bad_kid)


        self.gridLayout.addWidget(self.group_bad_kids, 3, 0, 1, 1)

        self.group_cookies_for_santa = QGroupBox(self.central_widget)
        self.group_cookies_for_santa.setObjectName(u"group_cookies_for_santa")
        sizePolicy4.setHeightForWidth(self.group_cookies_for_santa.sizePolicy().hasHeightForWidth())
        self.group_cookies_for_santa.setSizePolicy(sizePolicy4)
        self.group_cookies_for_santa.setFont(font)
        self.verticalLayout_5 = QVBoxLayout(self.group_cookies_for_santa)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.scrollArea = QScrollArea(self.group_cookies_for_santa)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setFrameShape(QFrame.Shape.NoFrame)
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 366, 120))
        self.verticalLayout_4 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_cookies = QLabel(self.scrollAreaWidgetContents)
        self.label_cookies.setObjectName(u"label_cookies")
        self.label_cookies.setMinimumSize(QSize(120, 0))
        self.label_cookies.setFrameShape(QFrame.Shape.StyledPanel)
        self.label_cookies.setWordWrap(True)

        self.verticalLayout_4.addWidget(self.label_cookies)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_5.addWidget(self.scrollArea)

        self.button_bake_cookie = QPushButton(self.group_cookies_for_santa)
        self.button_bake_cookie.setObjectName(u"button_bake_cookie")
        sizePolicy2.setHeightForWidth(self.button_bake_cookie.sizePolicy().hasHeightForWidth())
        self.button_bake_cookie.setSizePolicy(sizePolicy2)

        self.verticalLayout_5.addWidget(self.button_bake_cookie)

        self.button_go_to_eat_cookies = QPushButton(self.group_cookies_for_santa)
        self.button_go_to_eat_cookies.setObjectName(u"button_go_to_eat_cookies")
        sizePolicy2.setHeightForWidth(self.button_go_to_eat_cookies.sizePolicy().hasHeightForWidth())
        self.button_go_to_eat_cookies.setSizePolicy(sizePolicy2)

        self.verticalLayout_5.addWidget(self.button_go_to_eat_cookies)


        self.gridLayout.addWidget(self.group_cookies_for_santa, 3, 1, 1, 1)

        NewYearBossWindow.setCentralWidget(self.central_widget)

        self.retranslateUi(NewYearBossWindow)

        QMetaObject.connectSlotsByName(NewYearBossWindow)
    # setupUi

    def retranslateUi(self, NewYearBossWindow):
        NewYearBossWindow.setWindowTitle(QCoreApplication.translate("NewYearBossWindow", u"\u041f\u0430\u043d\u0435\u043b\u044c \u0443\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u044f \u041d\u043e\u0432\u044b\u043c \u0433\u043e\u0434\u043e\u043c", None))
        self.label_new_year_timer_header.setText(QCoreApplication.translate("NewYearBossWindow", u"\u0414\u043e \u041d\u043e\u0432\u043e\u0433\u043e \u0433\u043e\u0434\u0430 \u043e\u0441\u0442\u0430\u043b\u043e\u0441\u044c", None))
        self.label_new_year_timer.setText(QCoreApplication.translate("NewYearBossWindow", u"- \u0434\u043d., --:--:--", None))
        self.group_toy_generator.setTitle(QCoreApplication.translate("NewYearBossWindow", u"\u0424\u0430\u0431\u0440\u0438\u043a\u0430 \u0438\u0433\u0440\u0443\u0448\u0435\u043a", None))
        self.button_open_toys_file.setText(QCoreApplication.translate("NewYearBossWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u043f\u043b\u0430\u043d \u043f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0441\u0442\u0432\u0430", None))
        self.label_spacer.setText("")
        self.edit_toy_name.setPlaceholderText(QCoreApplication.translate("NewYearBossWindow", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 \u0438\u0433\u0440\u0443\u0448\u043a\u0438", None))
        self.edit_toy_count.setPlaceholderText(QCoreApplication.translate("NewYearBossWindow", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.button_add_toy.setText(QCoreApplication.translate("NewYearBossWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0438\u0433\u0440\u0443\u0448\u043a\u0443", None))
        self.group_snowflake_generator.setTitle(QCoreApplication.translate("NewYearBossWindow", u"\u0413\u0435\u043d\u0435\u0440\u0430\u0442\u043e\u0440 \u0441\u043d\u0435\u0436\u0438\u043d\u043e\u043a", None))
        self.label_snowflakes_per_second_header.setText(QCoreApplication.translate("NewYearBossWindow", u"\u041f\u0430\u0434\u0430\u0435\u0442 \u0441\u043d\u0435\u0436\u0438\u043d\u043e\u043a \u0432 \u0441\u0435\u043a\u0443\u043d\u0434\u0443:", None))
        self.label_snowflakes_per_second.setText(QCoreApplication.translate("NewYearBossWindow", u"-", None))
        self.edit_snowflakes.setPlaceholderText(QCoreApplication.translate("NewYearBossWindow", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0441\u043d\u0435\u0436\u0438\u043d\u043e\u043a", None))
        self.button_add_snowflakes.setText(QCoreApplication.translate("NewYearBossWindow", u"\u0423\u0432\u0435\u043b\u0438\u0447\u0438\u0442\u044c", None))
        self.button_remove_snowflakes.setText(QCoreApplication.translate("NewYearBossWindow", u"\u0423\u043c\u0435\u043d\u044c\u0448\u0438\u0442\u044c", None))
        self.group_bad_kids.setTitle(QCoreApplication.translate("NewYearBossWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u043d\u0435\u043f\u043e\u0441\u043b\u0443\u0448\u043d\u044b\u0445 \u0434\u0435\u0442\u0435\u0439", None))
        self.edit_bad_kid.setText("")
        self.edit_bad_kid.setPlaceholderText(QCoreApplication.translate("NewYearBossWindow", u"\u041a\u0442\u043e \u043d\u0435 \u0441\u043b\u0443\u0448\u0430\u043b \u0440\u043e\u0434\u0438\u0442\u0435\u043b\u0435\u0439?", None))
        self.button_add_bad_kid.setText(QCoreApplication.translate("NewYearBossWindow", u"\u041d\u0430\u043a\u0430\u0437\u0430\u043d \u26c8\ufe0f", None))
        self.group_cookies_for_santa.setTitle(QCoreApplication.translate("NewYearBossWindow", u"\u041f\u0435\u0440\u0435\u043a\u0443\u0441", None))
        self.label_cookies.setText("")
        self.button_bake_cookie.setText(QCoreApplication.translate("NewYearBossWindow", u"\u0418\u0441\u043f\u0435\u0447\u044c \u043f\u0435\u0447\u0435\u043d\u044c\u0435", None))
        self.button_go_to_eat_cookies.setText(QCoreApplication.translate("NewYearBossWindow", u"\u041f\u043e\u0439\u0442\u0438 \u043a\u0443\u0448\u0430\u0442\u044c", None))
    # retranslateUi

