from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout



class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")
        self.setFixedSize(320, 500)

        self.expression = ""

        self.v_main_lay = QVBoxLayout()
        self.h_1 = QHBoxLayout()
        self.h_2 = QHBoxLayout()
        self.h_3 = QHBoxLayout()
        self.h_4 = QHBoxLayout()
        self.h_5 = QHBoxLayout()

        self.lbl = QLabel("0")
        self.lbl.setStyleSheet("font-size: 32px; padding: 10px;")

        self.btn_0 = QPushButton("0")
        self.btn_1 = QPushButton("1")
        self.btn_2 = QPushButton("2")
        self.btn_3 = QPushButton("3")
        self.btn_4 = QPushButton("4")
        self.btn_5 = QPushButton("5")
        self.btn_6 = QPushButton("6")
        self.btn_7 = QPushButton("7")
        self.btn_8 = QPushButton("8")
        self.btn_9 = QPushButton("9")
        self.btn_q = QPushButton("+")
        self.btn_a = QPushButton("-")
        self.btn_k = QPushButton("*")
        self.btn_b = QPushButton("/")
        self.btn_v = QPushButton(".")
        self.btn_t = QPushButton("=")
        self.btn_u = QPushButton("C")

        self.h_1.addWidget(self.btn_7)
        self.h_1.addWidget(self.btn_8)
        self.h_1.addWidget(self.btn_9)
        self.h_1.addWidget(self.btn_b)

        self.h_2.addWidget(self.btn_4)
        self.h_2.addWidget(self.btn_5)
        self.h_2.addWidget(self.btn_6)
        self.h_2.addWidget(self.btn_k)

        self.h_3.addWidget(self.btn_1)
        self.h_3.addWidget(self.btn_2)
        self.h_3.addWidget(self.btn_3)
        self.h_3.addWidget(self.btn_a)

        self.h_4.addWidget(self.btn_u)
        self.h_4.addWidget(self.btn_0)
        self.h_4.addWidget(self.btn_v)
        self.h_4.addWidget(self.btn_q)

        self.h_5.addWidget(self.btn_t)

        self.v_main_lay.addWidget(self.lbl)
        self.v_main_lay.addLayout(self.h_1)
        self.v_main_lay.addLayout(self.h_2)
        self.v_main_lay.addLayout(self.h_3)
        self.v_main_lay.addLayout(self.h_4)
        self.v_main_lay.addLayout(self.h_5)

        self.setLayout(self.v_main_lay)

        self.btn_0.clicked.connect(lambda: self.test("0"))
        self.btn_1.clicked.connect(lambda: self.test("1"))
        self.btn_2.clicked.connect(lambda: self.test("2"))
        self.btn_3.clicked.connect(lambda: self.test("3"))
        self.btn_4.clicked.connect(lambda: self.test("4"))
        self.btn_5.clicked.connect(lambda: self.test("5"))
        self.btn_6.clicked.connect(lambda: self.test("6"))
        self.btn_7.clicked.connect(lambda: self.test("7"))
        self.btn_8.clicked.connect(lambda: self.test("8"))
        self.btn_9.clicked.connect(lambda: self.test("9"))

        self.btn_q.clicked.connect(lambda: self.test("+"))
        self.btn_a.clicked.connect(lambda: self.test("-"))
        self.btn_k.clicked.connect(lambda: self.test("*"))
        self.btn_b.clicked.connect(lambda: self.test("/"))
        self.btn_v.clicked.connect(lambda: self.test("."))

        self.btn_t.clicked.connect(self.hisoblash)
        self.btn_u.clicked.connect(self.clear)

    def test(self, value):
        self.expression += value
        self.lbl.setText(self.expression)

    def hisoblash(self):
        try:
            result = str(eval(self.expression))
            self.lbl.setText(result)
            self.expression = result
        except:
            self.lbl.setText("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.lbl.setText("0")


app = QApplication([])
win = Calculator()
win.show()
app.exec_()