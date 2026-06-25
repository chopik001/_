from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
        QApplication, QWidget,
        QHBoxLayout, QVBoxLayout,
        QGroupBox, QButtonGroup, QRadioButton,  
        QPushButton, QLabel)
from random import shuffle, randint

class Question():
        def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
                self.question = question
                self.right_answer = right_answer
                self.wrong1 = wrong1
                self.wrong2 = wrong2
                self.wrong3 = wrong3

questions_list = []
questions_list.append(Question("What's the highest grade in Poland?", "6", "5", "12", "100"))
questions_list.append(Question("What's the highest mountain in the world?", "Mount Everest", "Mount K2", "Mount Kanchenjunga", "Mount Cho Oyu"))
questions_list.append(Question("In what city is the Eiffel Tower?", "Paris", "London", "Ankara", "Berlin"))
questions_list.append(Question("What is the most downloaded extreme demon?", "Bloodbath", "Cataclysm", "Bloodlust", "Sonic Wave"))
questions_list.append(Question("What is the boiling point of water?", "100C", "120C", "80C", "140C"))
questions_list.append(Question("(Guess)What grade did I get two days ago?", "5", "6", "4", "3"))
questions_list.append(Question("what is the application to edit in roblox?", "Roblox Studio", "Roblox Editor", "Roblox", "Roblox Editing"))
questions_list.append(Question("In what year was minecraft released?", "In 2009", "In 2006", "In 2012", "In 2015"))

app = QApplication([])

button = QPushButton("Answer")
label_question = QLabel("In what year was minecraft released?")

RadioButtonGroup = QGroupBox("Answers")
radiobutton1 = QRadioButton("In 2009")
radiobutton2 = QRadioButton("In 2006")
radiobutton3 = QRadioButton("In 2012")
radiobutton4 = QRadioButton("In 2015")

RadioGroup = QButtonGroup()
RadioGroup.addButton(radiobutton1)
RadioGroup.addButton(radiobutton2)
RadioGroup.addButton(radiobutton3)
RadioGroup.addButton(radiobutton4)

layout1 = QHBoxLayout()
layout2 = QVBoxLayout()
layout3 = QVBoxLayout()

layout2.addWidget(radiobutton1)
layout2.addWidget(radiobutton2)
layout3.addWidget(radiobutton3)
layout3.addWidget(radiobutton4)

layout1.addLayout(layout2)
layout1.addLayout(layout3)
RadioButtonGroup.setLayout(layout1)

AnsGroupBox = QGroupBox("True Answer: ")
label_result = QLabel("True or False?")
label_correct = QLabel("In 2009")
label_stats = QLabel("")

line_res = QVBoxLayout()
line_res.addWidget(label_result, alignment=(Qt.AlignLeft | Qt.AlignTop))
line_res.addWidget(label_correct, alignment=Qt.AlignHCenter, stretch=2)
line_res.addWidget(label_stats, alignment=Qt.AlignHCenter)
AnsGroupBox.setLayout(line_res)

line1 = QHBoxLayout()
line2 = QHBoxLayout()
line3 = QHBoxLayout()

line1.addWidget(label_question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
line2.addWidget(RadioButtonGroup)
line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()

line3.addStretch(1)
line3.addWidget(button, stretch=2)
line3.addStretch(1)

main_line = QVBoxLayout()
main_line.addLayout(line1, stretch=2)
main_line.addLayout(line2, stretch=8)
main_line.addStretch(1)
main_line.addLayout(line3, stretch=1)
main_line.addStretch(1)
main_line.setSpacing(5)

def show_result():
        RadioButtonGroup.hide()
        AnsGroupBox.show()
        button.setText("Next question")

def show_question():
        RadioButtonGroup.show()
        AnsGroupBox.hide()
        button.setText("Answer")
        RadioGroup.setExclusive(False)
        radiobutton1.setChecked(False)
        radiobutton2.setChecked(False)
        radiobutton3.setChecked(False)
        radiobutton4.setChecked(False)
        RadioGroup.setExclusive(True)

answers = [radiobutton1, radiobutton2, radiobutton3, radiobutton4]

def ask(q: Question):
        shuffle(answers)
        answers[0].setText(q.right_answer)
        answers[1].setText(q.wrong1)
        answers[2].setText(q.wrong2)
        answers[3].setText(q.wrong3)
        label_question.setText(q.question)
        label_correct.setText(q.right_answer)
        show_question()

def show_correct(res):
    label_result.setText(res)
    rating = round(window.score / window.total * 100)
    label_stats.setText(f"Питань: {window.total}  |  Правильно: {window.score}  |  Рейтинг: {rating}%")
    show_result()

def check_answer():
        if answers[0].isChecked():
                window.score += 1
                show_correct("WOW! NICE!")
                print("Qustions:", window.total, "Right answers: ", window.score)
                print("Rating: ", (window.score/window.total * 100), "% ")
        else:
                if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
                        show_correct("WRONG ANSWER! TRY AGAIN!")
                        print("Rating: ", (window.score/window.total * 100), "% ")


def click_ok():
        if button.text() == "Answer":
                check_answer()
        else:
                next_question()

def next_question():
        window.total += 1
        print("Questions: ", window.total, "Right answers: ", window.score)
        cur_question = randint(0, len(questions_list) - 1)
        q = questions_list[cur_question]
        ask(q)

window = QWidget()
window.score = 0
window.total = 0
window.setLayout(main_line)
window.setWindowTitle("Memory Card")
window.cur_question = -1

button.clicked.connect(click_ok)
next_question()

window.show()
app.exec_()
