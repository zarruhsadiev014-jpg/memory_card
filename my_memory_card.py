from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QLabel,QVBoxLayout,QHBoxLayout,QRadioButton,QMessageBox,QGroupBox,QButtonGroup
from random import shuffle
from random import randint
main = QApplication([])
window = QWidget()
class Question():
    def __init__(self,question,right_otvet,wrong1,wrong2,wrong3):
        self.question = question
        self.right_otvet = right_otvet
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
questoin_list = []
questoin_list.append(Question('Государственный язык Бразилии?','Португальский','Английский','Испанский','Бразильский'))
questoin_list.append(Question('Какого цвета нет на флаге России?','Зеленый','Красный','Белый','Синий'))
questoin_list.append(Question('Национальная хижина якутов?','Ураса','Юрта','Иглу','Хата'))
window.total = 1
window.score = 1
window.setWindowTitle('Memory Card')
lb_question = QLabel('Какой национальности не существует?')
knopka = QPushButton('Ответить')
Prav = QGroupBox('Результат теста')
right2 = QLabel('Правильный ответ')
right = QLabel('Правильно/Неправильно')
lena = QVBoxLayout()
lena.addWidget(right, alignment = Qt.AlignCenter)
lena.addWidget(right2, alignment = Qt.AlignCenter)
Prav.setLayout(lena)


Radio = QGroupBox('Варианты ответов')
a = QRadioButton('Энцы')
b = QRadioButton('Смурфы')
c = QRadioButton('Чулымцы')
v = QRadioButton('Алеуты')
line1 = QHBoxLayout()
line2 = QVBoxLayout()
line3 = QVBoxLayout()
line2.addWidget(a)
line2.addWidget(b)
line3.addWidget(c)
line3.addWidget(v)
line1.addLayout(line2) 
line1.addLayout(line3)
Radio.setLayout(line1)
lain = QVBoxLayout()
lain.addWidget(lb_question, alignment = Qt.AlignCenter)
lain.addWidget(Radio, alignment = Qt.AlignCenter)
lain.addWidget(Prav, alignment = Qt.AlignCenter)
lain.addWidget(knopka, alignment = Qt.AlignCenter)
Prav.hide()

def show_result():
    Radio.hide()
    Prav.show()
    knopka.setText('Следующий вопрос')
def show_question():
    Radio.show()
    Prav.hide()
    knopka.setText('Ответить')
    Radio_btn = QButtonGroup()
    Radio_btn.addButton(a)
    Radio_btn.addButton(b)
    Radio_btn.addButton(c)
    Radio_btn.addButton(v)
    Radio_btn.setExclusive(False)
    a.setChecked(False) 
    b.setChecked(False) 
    c.setChecked(False) 
    v.setChecked(False) 
    Radio_btn.setExclusive(True)
def start_test():
    if knopka == 'Ответить':
        check_answer()
    if knopka == 'Следующий вопрос':
        show_question()
answer = [a, b, c, v ]
def ask(q: Question):
    shuffle(answer)
    answer[0].setText(q.right_otvet)
    answer[1].setText(q.wrong1)
    answer[2].setText(q.wrong2)
    answer[3].setText(q.wrong3)
    lb_question.setText(q.question)
    right2.setText(q.right_otvet)
    show_question()
def check_answer():
    if answer[0].isChecked():
        show_correct('Правильно')
        window.score += 1
        print('Статистика \n-Всего вопросов:',window.total,'\n-Правильных ответов:',window.score)
        print('Рейтинг:',(window.score/window.total*100),'%')
    else:
        if answer[1].isChecked() or answer[2].isChecked() or answer[3].isChecked():
            show_correct('Неверно!')
            print('Рейтинг:',(window.score/window.total*100),'%')
def next_question():
    window.total += 1
    print('Статистика \n-Всего вопросов:',window.total,'\n-Правильных ответов:',window.score)
    cur_queare = randint(0,len(questoin_list)-1)
    q = questoin_list[cur_queare]
    ask(q)
def click_ok():
    if knopka.text() == 'Ответить':
        check_answer() 
    else:
        next_question()
knopka.clicked.connect(click_ok)
def show_correct(res):
    right.setText(res)
    show_result()






next_question()
window.setLayout(lain)
window.show()
main.exec_()
