# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'inputwindowqrCRTQ.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QWidget)

class Ui_input_type(object):
    def setupUi(self, input_type):
        if not input_type.objectName():
            input_type.setObjectName(u"input_type")
        input_type.resize(500, 520)
        self.centralwidget = QWidget(input_type)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(80, 20, 221, 16))
        font = QFont()
        font.setFamilies([u"Montserrat"])
        font.setPointSize(12)
        self.label.setFont(font)
        self.combo_file_type = QComboBox(self.centralwidget)
        self.combo_file_type.addItem("")
        self.combo_file_type.addItem("")
        self.combo_file_type.addItem("")
        self.combo_file_type.setObjectName(u"combo_file_type")
        self.combo_file_type.setGeometry(QRect(80, 50, 201, 24))
        font1 = QFont()
        font1.setFamilies([u"Montserrat"])
        self.combo_file_type.setFont(font1)
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(80, 110, 331, 71))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.FilePathLineEdit = QLineEdit(self.horizontalLayoutWidget)
        self.FilePathLineEdit.setObjectName(u"FilePathLineEdit")
        self.FilePathLineEdit.setFont(font1)
        self.FilePathLineEdit.setReadOnly(True)

        self.horizontalLayout.addWidget(self.FilePathLineEdit)

        self.pushButton = QPushButton(self.horizontalLayoutWidget)
        self.pushButton.setObjectName(u"pushButton")
        font2 = QFont()
        font2.setFamilies([u"Montserrat"])
        font2.setBold(True)
        self.pushButton.setFont(font2)

        self.horizontalLayout.addWidget(self.pushButton)

        self.file_select_label = QLabel(self.centralwidget)
        self.file_select_label.setObjectName(u"file_select_label")
        self.file_select_label.setGeometry(QRect(80, 90, 141, 16))
        self.file_select_label.setFont(font)
        self.generate_btn = QPushButton(self.centralwidget)
        self.generate_btn.setObjectName(u"generate_btn")
        self.generate_btn.setGeometry(QRect(80, 280, 79, 24))
        self.generate_btn.setFont(font1)
        self.ens_label = QLabel(self.centralwidget)
        self.ens_label.setObjectName(u"ens_label")
        self.ens_label.setGeometry(QRect(80, 220, 271, 16))
        self.ens_label.setFont(font)
        self.file_pass = QLineEdit(self.centralwidget)
        self.file_pass.setObjectName(u"file_pass")
        self.file_pass.setGeometry(QRect(80, 250, 251, 21))
        self.file_pass.setFont(font1)
        self.file_pass.setCursor(QCursor(Qt.CursorShape.IBeamCursor))
        self.ens_label_2 = QLabel(self.centralwidget)
        self.ens_label_2.setObjectName(u"ens_label_2")
        self.ens_label_2.setGeometry(QRect(80, 330, 271, 16))
        self.ens_label_2.setFont(font)
        self.download_btn = QPushButton(self.centralwidget)
        self.download_btn.setObjectName(u"download_btn")
        self.download_btn.setGeometry(QRect(80, 360, 121, 24))
        self.download_btn.setFont(font1)
        input_type.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(input_type)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 33))
        input_type.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(input_type)
        self.statusbar.setObjectName(u"statusbar")
        input_type.setStatusBar(self.statusbar)

        self.retranslateUi(input_type)

        QMetaObject.connectSlotsByName(input_type)
    # setupUi

    def retranslateUi(self, input_type):
        input_type.setWindowTitle(QCoreApplication.translate("input_type", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("input_type", u"Pilih jenis sumber data", None))
        self.combo_file_type.setItemText(0, QCoreApplication.translate("input_type", u"Mandiri PDF e-statement", None))
        self.combo_file_type.setItemText(1, QCoreApplication.translate("input_type", u"Mandiri excel e-statement", None))
        self.combo_file_type.setItemText(2, QCoreApplication.translate("input_type", u"BRI PDF e-statement", None))

        self.pushButton.setText(QCoreApplication.translate("input_type", u"browse...", None))
        self.file_select_label.setText(QCoreApplication.translate("input_type", u"Pilih file", None))
        self.generate_btn.setText(QCoreApplication.translate("input_type", u"generate", None))
        self.ens_label.setText(QCoreApplication.translate("input_type", u"enskripsi", None))
        self.file_pass.setText("")
        self.ens_label_2.setText(QCoreApplication.translate("input_type", u"hasil", None))
        self.download_btn.setText(QCoreApplication.translate("input_type", u"download disini", None))
    # retranslateUi

