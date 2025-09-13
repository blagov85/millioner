"""Game Who wants to become a millioner?"""
import tkinter as tk
import random
from app_class import App
from questions import low_level, middle_level, high_level


def input_name(obj_game):
    """Початок гри"""
    obj_game.player_name = entry_input_name.get()
    if obj_game.player_name != "": #ім'я гравця не пусте
        entry_input_name.delete(0, tk.END) #очстити поле вводу імені гравця
        play_game(obj_game) #відображення вікна гри
        obj_game.num_question = 0
        # сформувати випадкові індекси питань з кожного рівня
        # global rand_ind_question
        obj_game.rand_ind_question.clear()
        #заповнення масиву випадковими індексами питань
        obj_game.rand_ind_question.extend(random.sample(range(0, 20), 5))
        obj_game.rand_ind_question.extend(random.sample(range(0, 20), 5))
        obj_game.rand_ind_question.extend(random.sample(range(0, 20), 5))
        show_question(obj_game) #відображення питання
        win_name.withdraw() #закрити вікно вводу імені гравця

def disable_close_button():
    """Закрити вікно гри - Закінчити гру"""
    win_name.destroy()

def show_question(obj_game):
    """Відображення питання, варіантів вдповідей"""
    current_level = None #вибраний рівень питань: легкий, середній, важкий
    # фон кнопок
    obj_game.btn_var_a["bg"] = COLOR_QUESTION
    obj_game.btn_var_b["bg"] = COLOR_QUESTION
    obj_game.btn_var_c["bg"] = COLOR_QUESTION
    obj_game.btn_var_d["bg"] = COLOR_QUESTION
    # кнопки активні
    obj_game.btn_var_a.config(state=tk.NORMAL)
    obj_game.btn_var_b.config(state=tk.NORMAL)
    obj_game.btn_var_c.config(state=tk.NORMAL)
    obj_game.btn_var_d.config(state=tk.NORMAL)
    obj_game.num_question += 1 #номер питання + 1
    obj_game.label_info["text"]  = f"Питання {obj_game.num_question}"
    rand_ind_values = []
    rand_ind_values = random.sample(range(0, 4), 4)
    if obj_game.num_question <= 5:
        current_level = low_level #легкий рівень
    elif 6 <= obj_game.num_question <= 10:
        current_level = middle_level #середній рівень
    elif 11 <= obj_game.num_question <= 15:
        current_level = high_level #тяжкий рівень
    if current_level is not None:
        # текст питання
        obj_game.label_question["text"] = (
            current_level)[obj_game.rand_ind_question[obj_game.num_question - 1]]["question"]
        # текст варіантів відповідей
        obj_game.btn_var_a["text"] = ("A: " +
            current_level[obj_game.rand_ind_question[obj_game.num_question - 1]]["var_answers"][rand_ind_values[0]])
        obj_game.btn_var_b["text"] = ("B: " +
            current_level[obj_game.rand_ind_question[obj_game.num_question - 1]]["var_answers"][rand_ind_values[1]])
        obj_game.btn_var_c["text"] = ("C: " +
            current_level[obj_game.rand_ind_question[obj_game.num_question - 1]]["var_answers"][rand_ind_values[2]])
        obj_game.btn_var_d["text"] = ("D: " +
            current_level[obj_game.rand_ind_question[obj_game.num_question - 1]]["var_answers"][rand_ind_values[3]])
        # правильна відповідб
        obj_game.right_answer = current_level[obj_game.rand_ind_question[obj_game.num_question - 1]]["var_answers"][0]

def correct_answer(obj_game, current_obj):
    """Дії після вірної відповіді"""
    # кнопка, що натиснута - фон зелений
    current_obj["bg"] = "green"
    # змінити суму в банку
    obj_game.label_sum["text"] = f"{obj_game.bank[obj_game.num_question]} грн"
    if obj_game.num_question < 15:
        # якщо номер питання менше 15
        # через 1 сек - нове птання
        win_name.after(1000, lambda: show_question(obj_game))
    else:
        # якщо номер питання = 15
        # закінчити гру
        end_game(obj_game)
        obj_game.label_info["text"] = "Вітаємо!\n\nВи закінчили гру і виграли\n\n1000000 грн!"

def wrong_answer(obj_game, current_obj):
    """Вибраний невірний варіант відповіді"""
    bank_win = 0
    # визначити суму виграшу:
    # № відповіді від 1 до 4 - 0 грн
    # № відповіді від 5 до 9 - 2000 грн
    # № відповіді від 10 до 14 - 60000 грн
    if 1 <= obj_game.num_question <= 5:
        bank_win = obj_game.bank[0]
    elif 6 <= obj_game.num_question <=10:
        bank_win = obj_game.bank[5]
    else:
        bank_win = obj_game.bank[10]
    obj_game.label_info["text"] = (f"Відповідь невірна\n\nПравильна відповідь: "
                                   f"{obj_game.right_answer}\n\n"
                                   f"Ваш виграш склав {bank_win} грн")
    obj_game.label_sum["text"] = f"{bank_win} грн"
    # натиснута кнопка - червоний фон
    current_obj["bg"] = "red"
    # визначити кнопку з текстом правильної відповіді і додати їй зелений фон
    if obj_game.right_answer == obj_game.btn_var_a["text"][3:]:
        obj_game.btn_var_a["bg"] = "green"
    elif obj_game.right_answer == obj_game.btn_var_b["text"][3:]:
        obj_game.btn_var_b["bg"] = "green"
    elif obj_game.right_answer == obj_game.btn_var_c["text"][3:]:
        obj_game.btn_var_c["bg"] = "green"
    elif obj_game.right_answer == obj_game.btn_var_d["text"][3:]:
        obj_game.btn_var_d["bg"] = "green"
    end_game(obj_game)

def check_answer(obj_game, button_id=None):
    """Перевірка вірності вибраного варіанту відповіді"""
    current_button = None # кнопка, що натиснута
    # кнопки з варіантами відповідей неактивні
    obj_game.btn_var_a.config(state=tk.DISABLED)
    obj_game.btn_var_b.config(state=tk.DISABLED)
    obj_game.btn_var_c.config(state=tk.DISABLED)
    obj_game.btn_var_d.config(state=tk.DISABLED)
    if button_id == "A":
        current_button = obj_game.btn_var_a
    elif button_id == "B":
        current_button = obj_game.btn_var_b
    elif button_id == "C":
        current_button = obj_game.btn_var_c
    elif button_id == "D":
        current_button = obj_game.btn_var_d
    if current_button is not None:
        # фон кнопки, що натиснута жовтий
        current_button["bg"] = "yellow"
        if obj_game.right_answer == current_button["text"][3:]:
            # вибраний варіант відповіді вірний
            win_name.after(1000, lambda: correct_answer(obj_game, current_button))
        else:
            # вибраний варіант відповіді НЕ вірний
            win_name.after(1000, lambda: wrong_answer(obj_game, current_button))

def get_money(obj_game):
    """Отримати гроші"""
    if not obj_game.is_new_game:
        # флаг - нова гра
        # перевірити правильний варіант відповіді
        check_answer(obj_game)
        # закінчити гру
        end_game(obj_game)
        obj_game.label_info["text"] = (f"Ви вибрали гроші!\n\nПравильна відповідь: "
                                f"{obj_game.right_answer}\n\n"
                                f"Ваш виграш склав {obj_game.bank[obj_game.num_question - 1]} грн")
    else:
        # флаг - НЕ нова гра
        # № питання 0
        obj_game.num_question = 0
        if obj_game.win is not None:
            # закрити вікно гри
            obj_game.win.withdraw()
        # показати форму вводу імені гравця
        win_name.deiconify()

def show_rating(obj_game):
    """Відображення вікна рейтингу гравця"""
    # створення вікна рейтингу гравця
    win_rating = tk.Toplevel()
    win_rating.geometry("320x600+500+50")
    win_rating.resizable(False, False)
    win_rating.configure(bg=COLOR_FORM)
    # створення об'єктів, що містять номери питань та суми питань
    label1_question = tk.Label(win_rating,
                               text="1",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label2_question = tk.Label(win_rating,
                               text="2",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label3_question = tk.Label(win_rating,
                               text="3",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label4_question = tk.Label(win_rating,
                               text="4",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label5_question = tk.Label(win_rating,
                               text="5",
                               fg="green",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label6_question = tk.Label(win_rating,
                               text="6",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label7_question = tk.Label(win_rating,
                               text="7",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label8_question = tk.Label(win_rating,
                               text="8",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label9_question = tk.Label(win_rating,
                               text="9",
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               bg=COLOR_FORM,
                               )
    label10_question = tk.Label(win_rating,
                                text="10",
                                fg="green",
                                font=("Arial", 12, "bold"),
                                anchor="e",
                                bg=COLOR_FORM,
                                )
    label11_question = tk.Label(win_rating,
                                text="11",
                                fg="white",
                                font=("Arial", 12, "bold"),
                                anchor="e",
                                bg=COLOR_FORM,
                                )
    label12_question = tk.Label(win_rating,
                                text="12",
                                fg="white",
                                font=("Arial", 12, "bold"),
                                anchor="e",
                                bg=COLOR_FORM,
                                )
    label13_question = tk.Label(win_rating,
                                text="13",
                                fg="white",
                                font=("Arial", 12, "bold"),
                                anchor="e",
                                bg=COLOR_FORM,
                                )
    label14_question = tk.Label(win_rating,
                                text="14",
                                fg="white",
                                font=("Arial", 12, "bold"),
                                anchor="e",
                                bg=COLOR_FORM,
                                )
    label15_question = tk.Label(win_rating,
                                text="15",
                                fg="green",
                                font=("Arial", 12, "bold"),
                                anchor="e",
                                bg=COLOR_FORM,
                                )
    label1_bank = tk.Label(win_rating,
                           text="100",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label2_bank = tk.Label(win_rating,
                           text="200",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label3_bank = tk.Label(win_rating,
                           text="500",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label4_bank = tk.Label(win_rating,
                           text="1000",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label5_bank = tk.Label(win_rating,
                           text="2000",
                           fg="green",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label6_bank = tk.Label(win_rating,
                           text="4000",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label7_bank = tk.Label(win_rating,
                           text="8000",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label8_bank = tk.Label(win_rating,
                           text="16000",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label9_bank = tk.Label(win_rating,
                           text="30000",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           bg=COLOR_FORM,
                           )
    label10_bank = tk.Label(win_rating,
                            text="60000",
                            fg="green",
                            font=("Arial", 12, "bold"),
                            bg=COLOR_FORM,
                            )
    label11_bank = tk.Label(win_rating,
                            text="100000",
                            fg="white",
                            font=("Arial", 12, "bold"),
                            bg=COLOR_FORM,
                            )
    label12_bank = tk.Label(win_rating,
                            text="200000",
                            fg="white",
                            font=("Arial", 12, "bold"),
                            bg=COLOR_FORM,
                            )
    label13_bank = tk.Label(win_rating,
                            text="300000",
                            fg="white",
                            font=("Arial", 12, "bold"),
                            bg=COLOR_FORM,
                            )
    label14_bank = tk.Label(win_rating,
                            text="500000",
                            fg="white",
                            font=("Arial", 12, "bold"),
                            bg=COLOR_FORM,
                            )
    label15_bank = tk.Label(win_rating,
                            text="1000000",
                            fg="green",
                            font=("Arial", 12, "bold"),
                            bg=COLOR_FORM,
                            )
    # словник: містить ключ - номер питання, значення - пру об'єктів номер питання та сума питання
    rating_dict = {
                    1: (label1_question, label1_bank), 2: (label2_question, label2_bank),
                    3: (label3_question, label3_bank), 4: (label4_question, label4_bank),
                    5: (label5_question, label5_bank), 6: (label6_question, label6_bank),
                    7: (label7_question, label7_bank), 8: (label8_question, label8_bank),
                    9: (label9_question, label9_bank), 10: (label10_question, label10_bank),
                    11: (label11_question, label11_bank), 12: (label12_question, label12_bank),
                    13: (label13_question, label13_bank), 14: (label14_question, label14_bank),
                    15: (label15_question, label15_bank)
                  }
    # містить об'єкт номеру питання, а потім об'єкт суми питання
    # та змінити фон цих об'єктів на жовтий
    obj_rating = None
    if obj_game.num_question > 1:
        obj_rating = rating_dict[obj_game.num_question - 1][0]
        obj_rating["bg"] = "yellow"
        obj_rating = rating_dict[obj_game.num_question - 1][1]
        obj_rating["bg"] = "yellow"
    # розташування об'єктів на формі Рейтинг питань
    for num_item in range(1,16):
        obj_rating = rating_dict[num_item][0]
        obj_rating.grid(row=15 - num_item, column=1, columnspan=1, stick="ewns")
        obj_rating = rating_dict[num_item][1]
        obj_rating.grid(row=15 - num_item, column=2, columnspan=5, stick="ewns")
    # створення стіки форми Рейтинг питань
    for col1 in range(8):
        win_rating.grid_columnconfigure(col1, minsize=40)
    for row1 in range(15):
        win_rating.grid_rowconfigure(row1, minsize=40)
    obj_game.win_rating = win_rating

def hint_hall(obj_game):
    """Форма підказка залу"""
    # створення форми Пілказка залу
    win_hint = tk.Toplevel()
    win_hint.geometry("320x240+500+200")
    win_hint.resizable(False, False)
    win_hint.configure(bg=COLOR_FORM)
    # кнопка Підказка залу неактивна
    obj_game.btn_hall.config(state=tk.DISABLED)
    rand_list = [] # список містить відсотки на кожне питання
    summa = 0 # містить суму відсотків варіантів відповідей
    # формування випадкових значень відсотків на варіанти відповідей
    for ind in range(0,3):
        if ind == 0:
            rand_list.append(random.randint(0,100))
        else:
            rand_list.append(random.randint(0, 100 - summa ))
        summa += rand_list[ind]
    rand_list.append(100 - summa)
    # об'єкти назв варіантів відповідей та відсотків на ці відповіді
    label_head_hint = tk.Label(win_hint,
                               text="ДОПОМОГА ЗАЛУ",
                               bg=COLOR_FORM,
                               fg="white",
                               font=("Arial", 12, "bold"),
                               )
    label_a_hint = tk.Label(win_hint,
                            text="A:",
                            bg=COLOR_FORM,
                            fg="white",
                            font=("Arial", 12, "bold"),
                            anchor="e",
                            )
    label_b_hint = tk.Label(win_hint,
                            text="B:",
                            bg=COLOR_FORM,
                            fg="white",
                            font=("Arial", 12, "bold"),
                            anchor="e",
                            )
    label_c_hint = tk.Label(win_hint,
                            text="C:",
                            bg=COLOR_FORM,
                            fg="white",
                            font=("Arial", 12, "bold"),
                            anchor="e",
                            )
    label_d_hint = tk.Label(win_hint,
                            text="D:",
                            bg=COLOR_FORM,
                            fg="white",
                            font=("Arial", 12, "bold"),
                            anchor="e",
                            )
    label_a_res_hint = tk.Label(win_hint,
                               text=f"{rand_list[0]}%",
                               bg=COLOR_FORM,
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               )
    label_b_res_hint = tk.Label(win_hint,
                               text=f"{rand_list[1]}%",
                               bg=COLOR_FORM,
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               )
    label_c_res_hint = tk.Label(win_hint,
                               text=f"{rand_list[2]}%",
                               bg=COLOR_FORM,
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               )
    label_d_res_hint = tk.Label(win_hint,
                               text=f"{rand_list[3]}%",
                               bg=COLOR_FORM,
                               fg="white",
                               font=("Arial", 12, "bold"),
                               anchor="e",
                               )
    # список кортежів об'єктів, згрупований за назвою варіанту та значенням відсотка
    hint_list = [(label_a_hint, label_a_res_hint), (label_b_hint, label_b_res_hint),
                 (label_c_hint, label_c_res_hint), (label_d_hint, label_d_res_hint)]
    label_head_hint.grid(row=0,column=0, columnspan=8, stick="ewns")
    # розташування об'єктів у сітці форми
    for hint_item in range(0,4):
        hint_obj = hint_list[hint_item][0]
        hint_obj.grid(row=hint_item + 1, column=1, columnspan=3, stick="ewns")
        hint_obj = hint_list[hint_item][1]
        hint_obj.grid(row=hint_item + 1, column=4, columnspan=1, stick="ewns")
    # створення сітки форми
    for col_hint in range(8):
        win_hint.grid_columnconfigure(col_hint, minsize=40)
    for col_hint in range(6):
        win_hint.grid_rowconfigure(col_hint, minsize=40)
    obj_game.win_hint = win_hint

def hint_friend(obj_game):
    """Підказка друга"""
    # створення форми
    win_hint = tk.Toplevel()
    win_hint.geometry("320x240+500+200")
    win_hint.resizable(False, False)
    win_hint.configure(bg=COLOR_FORM)
    # кнопка пПідказка друга неактивна
    obj_game.btn_friend.config(state=tk.DISABLED)
    # список варіантів відповідей
    variants = ["A", "B", "C", "D"]
    # створення об'єктів форми Підказка друга
    label_head_hint = tk.Label(win_hint,
                               text="ДОПОМОГА ДРУГА",
                               bg=COLOR_FORM,
                               fg="white",
                               font=("Arial", 12, "bold"),
                               )
    label1_hint = tk.Label(win_hint,
                           text="Я ВВАЖАЮ,",
                           bg=COLOR_FORM,
                           fg="white",
                           font=("Arial", 12, "bold"),
                           )
    label2_hint = tk.Label(win_hint,
                           text="ПРАВИЛЬНА ВІДПОВІДЬ",
                           bg=COLOR_FORM,
                           fg="white",
                           font=("Arial", 12, "bold"),
                           )
    label3_hint = tk.Label(win_hint,
                           text=f"Є ВАРІАНТ {random.choice(variants)}",
                           bg=COLOR_FORM,
                           fg="white",
                           font=("Arial", 12, "bold"),
                           )
    # розташування об'єктів на сітці формі
    label_head_hint.grid(row=0, column=0, columnspan=1, stick="ewns")
    label1_hint.grid(row=2, column=0, columnspan=1, stick="ewns")
    label2_hint.grid(row=3, column=0, columnspan=1, stick="ewns")
    label3_hint.grid(row=4, column=0, columnspan=1, stick="ewns")
    win_hint.grid_columnconfigure(0, minsize=320)
    # створення сітки форми
    for col_hint in range(6):
        win_hint.grid_rowconfigure(col_hint, minsize=40)
    obj_game.win_hint = win_hint

def hint_50(obj_game):
    """Підказка 50 на 50"""
    # кнопка Підказка 50 на 50 неактивна
    obj_game.btn_50.config(state=tk.DISABLED)
    # список містить об'єкти кнопок - варіантів відовідей
    btn_list = [obj_game.btn_var_a, obj_game.btn_var_b, obj_game.btn_var_c, obj_game.btn_var_d]
    btn_random_list = [] # список випадкових елементів кнопок
    while True:
        # отримання списку випадкових елементів кнопок
        # повторити дію, якщо присутня кнопка з правильною відповіддю
        # тобто, отримати дві випадкові кнопки тільки з неправильною відповіддю
        btn_random_list = random.sample(btn_list, 2)
        if (obj_game.right_answer not in
                (btn_random_list[0]["text"][3:], btn_random_list[1]["text"][3:])):
            break
    # з отриманих кнопок прибрати текст варіантів відповідей та зробити їх неактивними
    btn_random_list[0]["text"] = ""
    btn_random_list[0].config(state=tk.DISABLED)
    btn_random_list[1]["text"] = ""
    btn_random_list[1].config(state=tk.DISABLED)

def end_game(obj_game):
    """Дії після закінчення гри"""
    #кнопки підказок та рейтнгу неактивні
    obj_game.btn_friend.config(state=tk.DISABLED)
    obj_game.btn_hall.config(state=tk.DISABLED)
    obj_game.btn_50.config(state=tk.DISABLED)
    obj_game.btn_rating.config(state=tk.DISABLED)
    obj_game.btn_get["text"] = "НОВА ГРА"
    #флаг - нова гра
    obj_game.is_new_game = True

def play_game(obj_game):
    """Форма з об'єктами гри"""
    win = tk.Toplevel() #створення форми гри
    win.geometry("800x600+250+50")
    win.resizable(False, False)
    win.protocol("WM_DELETE_WINDOW", disable_close_button) #при закритті форми завершити гру
    win.configure(bg=COLOR_FORM)
    if len(obj_game.player_name) > 12: #ім'я гравця до 12 символів
        obj_game.player_name = obj_game.player_name[:12]
    label1 = tk.Label(win,  #текст Ім'я
                      text="ІМ'Я",
                      bg=COLOR_INFO,
                      fg="white",
                      font=("Arial", 12, "bold"),
                      )
    label_name = tk.Label(win,  #текст імені гравця
                          text=obj_game.player_name.upper(),
                          bg=COLOR_INFO,
                          fg="white",
                          font=("Arial", 12, "bold"),
                          )
    label3 = tk.Label(win,  #текст Ваша сума
                      text="ВАША СУМА",
                      bg=COLOR_INFO,
                      fg="white",
                      font=("Arial", 12, "bold"),
                      )
    label_sum = tk.Label(win,  #текст виграної суми
                         text="0 грн",
                         bg=COLOR_INFO,
                         fg="white",
                         font=("Arial", 12, "bold"),
                         )
    label5 = tk.Label(win,  #текст Позиція
                      text="ПОЗИЦІЯ",
                      bg=COLOR_INFO,
                      fg="white",
                      font=("Arial", 12, "bold"),
                      )
    btn_rating = tk.Button(win,  #кнопка Переглянкьт рейтинг
                           text="ПЕРЕГЛЯНУТИ",
                           bg=COLOR_INFO,
                           activebackground=COLOR_INFO,
                           fg="white",
                           font=("Arial", 12, "bold"),
                           disabledforeground="white",
                           activeforeground="white",
                           command=lambda: show_rating(obj_game)
                           )
    btn_get = tk.Button(win,  #кнопка Забрти гроші та Нова гра
                        text="ЗАБРАТИ ГРОШІ",
                        bg=COLOR_INFO,
                        activebackground=COLOR_INFO,
                        fg="white",
                        font=("Arial", 12, "bold"),
                        disabledforeground="white",
                        activeforeground="white",
                        command=lambda: get_money(obj_game)
                        )
    label10 = tk.Label(win,  #текст Підказки
                       text="ПІДКАЗКИ",
                       bg=COLOR_INFO,
                       fg="white",
                       font=("Arial", 12, "bold"),
                       )
    btn_friend = tk.Button(win,  #кнопка підказки друга
                           text="ДРУГ",
                           bg=COLOR_INFO,
                           activebackground=COLOR_INFO,
                           fg="white",
                           font=("Arial", 12, "bold"),
                           activeforeground="white",
                           command=lambda: hint_friend(obj_game)
                           )
    btn_hall = tk.Button(win,  #кнопка підказки залу
                         text="ЗАЛ",
                         bg=COLOR_INFO,
                         activebackground=COLOR_INFO,
                         fg="white",
                         font=("Arial", 12, "bold"),
                         activeforeground="white",
                         command=lambda: hint_hall(obj_game)
                         )
    btn_50 = tk.Button(win,  #кнопка підказки 50 на 50
                       text="50:50",
                       bg=COLOR_INFO,
                       activebackground=COLOR_INFO,
                       fg="white",
                       font=("Arial", 12, "bold"),
                       activeforeground="white",
                       command=lambda: hint_50(obj_game)
                       )
    label_info = tk.Label(win,  #текст Номеру питання, виграли, програли
                          text="ІНФОРМАЦІЯ",
                          bg=COLOR_FORM,
                          fg="white",
                          font=("Arial", 12, "bold"),
                          disabledforeground="white",
                          activeforeground="white",
                          )
    label_question = tk.Label(win, #текст питання
                      text="ПИТАННЯ",
                      bg="#3A25B3",
                      fg="white",
                      font=("Arial", 12, "bold"),
                      )
    btn_var_a = tk.Button(win,  #кнопка з текстом варіанта відповіді А
                          text="A",
                          bg=COLOR_QUESTION,
                          activebackground="yellow",
                          fg="white",
                          font=("Arial", 12, "bold"),
                          disabledforeground="white",
                          activeforeground="white",
                          anchor="w",
                          command=lambda: check_answer(obj_game, "A")
                          )
    btn_var_b = tk.Button(win,  #кнопка з текстом варіанта відповіді В
                          text="B",
                          bg=COLOR_QUESTION,
                          activebackground="yellow",
                          fg="white",
                          font=("Arial", 12, "bold"),
                          disabledforeground="white",
                          activeforeground="white",
                          anchor="w",
                          command=lambda: check_answer(obj_game, "B")
                          )
    btn_var_c = tk.Button(win,  #кнопка з текстом варіанта відповіді С
                          text="C",
                          bg=COLOR_QUESTION,
                          activebackground="yellow",
                          fg="white",
                          font=("Arial", 12, "bold"),
                          disabledforeground="white",
                          activeforeground="white",
                          anchor="w",
                          command=lambda: check_answer(obj_game, "C")
                          )
    btn_var_d = tk.Button(win,  #кнопка з текстом варіанта відповіді D
                          text="D:",
                          bg=COLOR_QUESTION,
                          activebackground="yellow",
                          fg="white",
                          font=("Arial", 12, "bold"),
                          disabledforeground="white",
                          activeforeground="white",
                          anchor="w",
                          command=lambda: check_answer(obj_game, "D")
                          )
    # розміщення об'єктів у сітці форми
    label1.grid(row=0,column=0, columnspan=4, stick="ewns", padx=5, pady=3)
    label_name.grid(row=1,column=0, columnspan=4, stick="ewns", padx=5)
    label3.grid(row=0,column=4, columnspan=4, stick="ewns", padx=5, pady=3)
    label_sum.grid(row=1,column=4, columnspan=4, stick="ewns", padx=5)
    btn_get.grid(row=3,column=0, columnspan=8, stick="ewns", padx=5)
    label5.grid(row=0,column=10, columnspan=4, stick="ewns", padx=5, pady=3)
    btn_rating.grid(row=1,column=10, columnspan=4, stick="ewns", padx=5)
    label10.grid(row=0,column=14, columnspan=6, stick="ewns", padx=5, pady=3)
    btn_hall.grid(row=1,column=14, columnspan=2, stick="ewns", padx=5)
    btn_friend.grid(row=1,column=16, columnspan=2, stick="ewns", padx=5)
    btn_50.grid(row=1,column=18, columnspan=2, stick="ewns", padx=5)
    label_info.grid(row=5,column=0, columnspan=20, rowspan=4, stick="ewns", padx=5,)
    label_question.grid(row=10,column=0, columnspan=20, rowspan=2, stick="ewns", padx=5, pady=5)
    btn_var_a.grid(row=12, column=0, columnspan=10, stick="ewns", padx=5, pady=5)
    btn_var_b.grid(row=12, column=10, columnspan=10, stick="ewns", padx=5, pady=5)
    btn_var_c.grid(row=13, column=0, columnspan=10, stick="ewns", padx=5, pady=5)
    btn_var_d.grid(row=13, column=10, columnspan=10, stick="ewns", padx=5, pady=5)
    # створення сітки форми
    for col in range(20):
        win.grid_columnconfigure(col, minsize=40)
    for row in range(15):
        win.grid_rowconfigure(row, minsize=40)
    obj_game.win = win
    obj_game.btn_var_a = btn_var_a
    obj_game.btn_var_b = btn_var_b
    obj_game.btn_var_c = btn_var_c
    obj_game.btn_var_d = btn_var_d
    obj_game.btn_friend = btn_friend
    obj_game.btn_hall = btn_hall
    obj_game.btn_50 = btn_50
    obj_game.btn_get = btn_get
    obj_game.btn_rating = btn_rating
    obj_game.label_info = label_info
    obj_game.label_question = label_question
    obj_game.label_sum = label_sum


app = App()
COLOR_FORM = "#424538"
COLOR_INFO = "#6154BA"
COLOR_QUESTION = "#3A25B3"
app.bank = {
            0: 0, 1: 100, 2: 200, 3: 500, 4: 1000, 5: 2000, 6: 4000, 7: 8000, 8: 16000,
            9: 30000, 10: 60000, 11: 100000, 12: 200000, 13: 300000, 14: 500000, 15: 1000000
        } #словник номер питання - сума виграшу

win_name = tk.Tk() #початок прогрми
win_name.geometry("320x200+500+250")
win_name.resizable(False, False) #не змінювати розміри вікна
win_name.configure(bg=COLOR_FORM)
label_input_name = tk.Label(win_name,  #текст Ваше ім'я
                            text="Введіть Ваше ім'я",
                            bg=COLOR_INFO,
                            fg="white",
                            font=("Arial", 12, "bold"),
                            )
entry_input_name = tk.Entry(win_name,  #поле ввоу імені
                            bg=COLOR_INFO,
                            fg="white",
                            justify="center",
                            font=("Arial", 12, "bold"),
                            )
btn_input_name = tk.Button(win_name,  #кнопка підтвердити
                           text="ПІДТВЕРДИТИ",
                           bg=COLOR_INFO,
                           activebackground="blue",
                           fg="white",
                           font=("Arial", 12, "bold"),
                           command=lambda: input_name(app)
                           )
#розміщення об'єктів у сітці (положення та розмір)
label_input_name.grid(row=1,column=1, columnspan=6, stick="ewns", padx=5, pady=5)
entry_input_name.grid(row=2,column=1, columnspan=6, stick="ewns", padx=5, pady=5)
btn_input_name.grid(row=3,column=1, columnspan=6, stick="ewns", padx=5, pady=5)
#створення сітки розміщення об'єктів
for col_name in range(8):
    win_name.grid_columnconfigure(col_name, minsize=40)
for row_name in range(5):
    win_name.grid_rowconfigure(row_name, minsize=40)

win_name.mainloop()
