from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox, QRadioButton, QComboBox,QListWidget
import os
import json

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# self.cmb_gender.setCurrentIndex(-1) buni chatbotdan o'rganib keyin qo'lladim

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("font-size: 20px")

        self.v_main_lay=QVBoxLayout()

        self.main_lbl=QLabel( "👨‍💻Employee Managemnet")
        self.main_lbl.setStyleSheet("font-size: 32px; font-weight:bold;color: black")
        self.v_main_lay.addWidget(self.main_lbl)

        self.search_edit=QLineEdit()
        self.search_edit.setPlaceholderText("Enter employee fullname: Name Second")
        self.v_main_lay.addWidget(self.search_edit)

        self.btn_search=QPushButton("🔍Search Employee")
        self.btn_search.setStyleSheet("background:dodgerblue; color: white;font-size:16px;font-weight:bold; border-radius: 12px; padding : 12px")
        self.v_main_lay.addWidget(self.btn_search)
        self.btn_search.clicked.connect(self.Searching)

        self.edit_fullname=QLineEdit()
        self.edit_fullname.setPlaceholderText("Full Name")
        self.v_main_lay.addWidget(self.edit_fullname)

        self.edit_age=QLineEdit()
        self.edit_age.setPlaceholderText("Age")
        self.v_main_lay.addWidget(self.edit_age)
        

        self.edit_number=QLineEdit()
        self.edit_number.setPlaceholderText("998901234567")
        self.v_main_lay.addWidget(self.edit_number)

        self.edit_email=QLineEdit()
        self.edit_email.setPlaceholderText("Email Address")
        self.v_main_lay.addWidget(self.edit_email)

        self.cmb_gender=QComboBox()
        self.cmb_gender.addItems(["Male","Female"])
        self.v_main_lay.addWidget(self.cmb_gender)

        self.cmb_department=QComboBox()
        self.cmb_department.addItems([
            "Human Resources",
            "Accounting",
            "Finance",
            "Academic Affairs",
            "IT",
            "Legal Affairs",
            "International Relations",
            "Research",
            "Marketing",
            "Admissions",
            "Quality Assurance",
            "Student Affairs",
            "Security",
            "Procurement"
        ])
        self.v_main_lay.addWidget(self.cmb_department)

        self.btn_edit=QPushButton("🔁Edit Employee")
        self.btn_edit.setStyleSheet("background:dodgerblue; color: white;font-size:16px;font-weight:bold; border-radius: 12px; padding : 12px")
        self.v_main_lay.addWidget(self.btn_edit)
        self.btn_edit.clicked.connect(self.Editing)

        self.setLayout(self.v_main_lay)
    def Searching(self):
        with open("employees2.json") as f:
            data = json.load(f)

        fullname=self.search_edit.text()
        if fullname=="":
            QMessageBox.warning(self, "bo'sh", "Ism va Familiyani to'liq kiriting🤨")
        else:
            for xodim in data:
                if xodim["fullname"].strip().lower()==fullname.strip().lower():
                    self.edit_fullname.setText(xodim["fullname"])
                    self.edit_age.setText(str(xodim["age"]))
                    self.edit_number.setText(xodim["number"])
                    self.edit_email.setText(xodim["email"])
                    self.cmb_gender.setCurrentText(xodim["gender"])
                    self.cmb_department.setCurrentText(xodim["department"])
                    return True

            else:
                QMessageBox.warning(self,"xato","Bunday ismli xodim topilmadi🤷")

    def Editing(self):
        fullname_editing=self.edit_fullname.text()
        age=self.edit_age.text()
        if not  age.isdecimal() or not 1<=int(age)<=100:
            QMessageBox.warning(self,"age","Yoshga 1 va 100 orasidagi raqam kiritilishi shart!🤨")
            return
        number=self.edit_number.text()
        if not  number.isdecimal():
            QMessageBox.warning(self,"raqam","Telefon raqam faqat raqamlardan iborat bo'lishi kerak 🧐")
            return
        email=self.edit_email.text()
        gender=self.cmb_gender.currentText()
        department=self.cmb_department.currentText()
        with open("employees2.json") as f:
            data =json.load(f)
        fullname=self.search_edit.text()
        for xodim in data:
            if xodim["fullname"].strip().lower()==fullname.strip().lower():
                xodim["fullname"]=fullname_editing
                xodim["age"]=age
                xodim["number"]=number
                xodim["email"]=email
                xodim["gender"]=gender
                xodim["department"]=department
                self.search_edit.clear()
                self.edit_email.clear()
                self.edit_fullname.clear()
                self.edit_age.clear()
                self.edit_number.clear()
                self.cmb_department.setCurrentIndex(-1)
                self.cmb_gender.setCurrentIndex(-1)
                break
        else:
            QMessageBox.warning(self,"O'zgarish",f"""O'zgartirishdan oldin kiritilgan fullname o'zgartirilgan,
            Iltimos fullname ni asl shaklini qaytadan yozing""")
            return

        with open("employees2.json","w") as f:
            json.dump(data,f,indent=4)
        QMessageBox.information(self,"info","Xodim malumotlari muvaffaqiyatli yangilandi🎉😁")


app=QApplication([])
win=MainWindow()
win.show()
app.exec_()
