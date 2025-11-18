from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QListWidget, QLineEdit, QTextEdit, QInputDialog
import json
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Умные заметки')
main_win.resize(900, 600)
text = QTextEdit()
title_note = QLabel('Список заметок')
note_list = QListWidget()
create_note_btn = QPushButton('Создать заметку')
delete_note_btn = QPushButton('Удалить заметку')
save_note_btn = QPushButton('Сохранить заметку')
title_tag = QLabel('Список тегов')
tag_list = QListWidget()
input_tag = QLineEdit()
input_tag.setPlaceholderText('Введите тег...')
add_tag_btn = QPushButton('Добавить к заметке')
del_tag_btn = QPushButton('Открепить от заметки')
search_note_btn = QPushButton('Искать заметки по тегу')
vertical_lay1 = QVBoxLayout()
vertical_lay2 = QVBoxLayout()
vertical_lay1.addWidget(text)
vertical_lay2.addWidget(title_note, alignment = Qt.AlignLeft)
vertical_lay2.addWidget(note_list)
horisontal_lay1 = QHBoxLayout()
horisontal_lay1.addWidget(create_note_btn)
horisontal_lay1.addWidget(delete_note_btn)
vertical_lay2.addLayout(horisontal_lay1)
vertical_lay2.addWidget(save_note_btn)
vertical_lay2.addWidget(title_tag, alignment = Qt.AlignLeft)
vertical_lay2.addWidget(tag_list)
vertical_lay2.addWidget(input_tag)
horisontal_lay2 = QHBoxLayout()
horisontal_lay2.addWidget(add_tag_btn)
horisontal_lay2.addWidget(del_tag_btn)
vertical_lay2.addLayout(horisontal_lay2)
vertical_lay2.addWidget(search_note_btn)
main_lay = QHBoxLayout()
main_lay.addLayout(vertical_lay1, 60)
main_lay.addLayout(vertical_lay2, 40)
main_lay.setSpacing(15)
main_win.setLayout(main_lay)
def show_note():
    note = note_list.selectedItems()[0].text()
    tag_list.clear()
    tag_list.addItems(notes[note]['теги'])
    text.setText(notes[note]['текст'])
def add_note():
    note_name, OK = QInputDialog.getText(main_win, 'Создать заметку', 'Название заметки:')
    if OK and note_name != '':
        notes[note_name] = {'текст' : '', 'теги' : []}
        note_list.addItem(note_name)
def del_note():
    if note_list.selectedItems():
        note = note_list.selectedItems()[0].text()
        del notes[note]
        with open('notes_data.json', 'w', encoding = 'utf-8') as file:
            json.dump(notes, file, ensure_ascii = False, sort_keys = True)
        note_list.clear()
        note_list.addItems(notes)
        text.clear()
        tag_list.clear()
    else:
        print('Заметка не выбрана')
def save_note():
    if note_list.selectedItems():
        note = note_list.selectedItems()[0].text()
        txt = text.toPlainText()
        notes[note]['текст'] = txt
        with open('notes_data.json', 'w', encoding = 'utf-8') as file:
            json.dump(notes, file, ensure_ascii = False, sort_keys = True)
    else:
        print('Заметка не выбрана')
def add_tag():
    if note_list.selectedItems():
        if input_tag.text() != '':
            note = note_list.selectedItems()[0].text()
            tag = input_tag.text()
            notes[note]['теги'].append(tag)
            with open('notes_data.json', 'w', encoding = 'utf-8') as file:
                json.dump(notes, file, ensure_ascii = False, sort_keys = True)
            tag_list.clear()
            tag_list.addItems(notes[note]['теги'])
            input_tag.clear()
        else:
            print('Название заметки пустое')
    else:
        print('Заметка не выбрана')
def del_tag():
    if note_list.selectedItems():
        if tag_list.selectedItems():
            note = note_list.selectedItems()[0].text()
            tag = tag_list.selectedItems()[0].text()
            notes[note]['теги'].remove(tag)
            with open('notes_data.json', 'w', encoding = 'utf-8') as file:
                json.dump(notes, file, ensure_ascii = False, sort_keys = True)
            tag_list.clear()
            tag_list.addItems(notes[note]['теги'])
        else:
            print('Тег не выбран')
    else:
        print('Заметка не выбрана')
def search_tag():
    if search_note_btn.text() == 'Искать заметки по тегу':
        if input_tag.text() != '':
            notes_filtered = []
            tag_name = input_tag.text()
            for note in notes:
                if tag_name in notes[note]['теги']:
                    notes_filtered.append(note)
            note_list.clear()
            note_list.addItems(notes_filtered)
            search_note_btn.setText('Сбросить поиск')
    else:
        note_list.clear()
        note_list.addItems(notes)
        search_note_btn.setText('Искать заметки по тегу')
        input_tag.clear()
search_note_btn.clicked.connect(search_tag)
del_tag_btn.clicked.connect(del_tag)
add_tag_btn.clicked.connect(add_tag)
delete_note_btn.clicked.connect(del_note)
save_note_btn.clicked.connect(save_note)
create_note_btn.clicked.connect(add_note)
try:
    with open('notes_data.json', 'r', encoding = 'utf-8') as file:
        notes = json.load(file)
except:
    notes = {'Добро пожаловать!' : {'текст' : 'В этом приложении можно создавать заметки с тегами.', 'теги' : ['умные заметки', 'иструкция']}}
    with open('notes_data.json', 'w', encoding = 'utf-8') as file:
        json.dump(notes, file, ensure_ascii = False)
    with open('notes_data.json', 'r', encoding = 'utf-8') as file:
        notes = json.load(file)
note_list.addItems(notes)
note_list.itemClicked.connect(show_note)
main_win.show()
app.exec_()