"""Опис класу App"""
class App:
    """Глобальні об'єкти гри"""
    def __init__(self):
        self._win = None
        self._win_rating = None
        self._win_hint = None
        self._btn_var_a = None
        self._btn_var_b = None
        self._btn_var_c = None
        self._btn_var_d = None
        self._btn_hall = None
        self._btn_friend = None
        self._btn_50 = None
        self._btn_get = None
        self._label_question = None
        self._label_info = None
        self._label_sum = None
        self._player_name= None
        self._num_question = None
        self._rand_ind_question = []
        self._bank = []
        self._right_answer = None
        self._is_new_game = False

    @property
    def win(self):
        """Вікно гри"""
        return self._win

    @win.setter
    def win(self, win):
        """Вікно гри"""
        self._win = win

    @property
    def win_rating(self):
        """Вікно положення гравця"""
        return self._win_rating

    @win_rating.setter
    def win_rating(self, win_rating):
        """Вікно положення гравця"""
        self._win_rating = win_rating

    @property
    def win_hint(self):
        """Вікно підказки"""
        return self._win_hint

    @win_hint.setter
    def win_hint(self, win_hint):
        """Вікно підказки"""
        self._win_hint = win_hint

    @property
    def btn_var_a(self):
        """Кнопка з текстом варіантом А відповіді на запитання"""
        return self._btn_var_a

    @btn_var_a.setter
    def btn_var_a(self, btn_var_a):
        """Кнопка з текстом варіантом А відповіді на запитання"""
        self._btn_var_a = btn_var_a

    @property
    def btn_var_b(self):
        """Кнопка з текстом варіантом В відповіді на запитання"""
        return self._btn_var_b

    @btn_var_b.setter
    def btn_var_b(self, btn_var_b):
        """Кнопка з текстом варіантом В відповіді на запитання"""
        self._btn_var_b = btn_var_b

    @property
    def btn_var_c(self):
        """Кнопка з текстом варіантом С відповіді на запитання"""
        return self._btn_var_c

    @btn_var_c.setter
    def btn_var_c(self, btn_var_c):
        """Кнопка з текстом варіантом С відповіді на запитання"""
        self._btn_var_c = btn_var_c

    @property
    def btn_var_d(self):
        """Кнопка з текстом варіантом D відповіді на запитання"""
        return self._btn_var_d

    @btn_var_d.setter
    def btn_var_d(self, btn_var_d):
        """Кнопка з текстом варіантом D відповіді на запитання"""
        self._btn_var_d = btn_var_d

    @property
    def btn_hall(self):
        """Кнопка - отримати підказку зала"""
        return self._btn_hall

    @btn_hall.setter
    def btn_hall(self, btn_hall):
        """Кнопка - отримати підказку зала"""
        self._btn_hall = btn_hall

    @property
    def btn_friend(self):
        """Кнопка - отримати підказку друга"""
        return self._btn_friend

    @btn_friend.setter
    def btn_friend(self, btn_friend):
        """Кнопка - отримати підказку друга"""
        self._btn_friend = btn_friend

    @property
    def btn_50(self):
        """Кнопка - отримати підказку 50 на 50"""
        return self._btn_50

    @btn_50.setter
    def btn_50(self, btn_50):
        """Кнопка - отримати підказку 50 на 50"""
        self._btn_50 = btn_50

    @property
    def btn_get(self):
        """Кнопка - отримати гроші / Нова гра"""
        return self._btn_get

    @btn_get.setter
    def btn_get(self, btn_get):
        """Кнопка - отримати гроші / Нова гра"""
        self._btn_get = btn_get

    @property
    def label_question(self):
        """Поле з тексто запитання"""
        return self._label_question

    @label_question.setter
    def label_question(self, label_question):
        """Поле з тексто запитання"""
        self._label_question = label_question

    @property
    def label_info(self):
        """Поле з текстом інформації"""
        return self._label_info

    @label_info.setter
    def label_info(self, label_info):
        """Поле з текстом інформації"""
        self._label_info = label_info

    @property
    def label_sum(self):
        """Поле з текстом суми виграшу"""
        return self._label_sum

    @label_sum.setter
    def label_sum(self, label_sum):
        """Поле з текстом суми виграшу"""
        self._label_sum = label_sum

    @property
    def player_name(self):
        """Ім'я гравця"""
        return self._player_name

    @player_name.setter
    def player_name(self, player_name):
        """Ім'я гравця"""
        self._player_name = player_name

    @property
    def num_question(self):
        """Номер запитання"""
        return self._num_question

    @num_question.setter
    def num_question(self, num_question):
        """Номер запитання"""
        self._num_question = num_question

    @property
    def rand_ind_question(self):
        """Список з випадковими індексами запитань"""
        return self._rand_ind_question

    @rand_ind_question.setter
    def rand_ind_question(self, rand_ind_question):
        """Список з випадковими індексами запитань"""
        self._rand_ind_question = rand_ind_question

    @property
    def bank(self):
        """Список з сумами виграшу на номер питання"""
        return self._bank

    @bank.setter
    def bank(self, bank):
        """Список з сумами виграшу на номер питання"""
        self._bank = bank

    @property
    def right_answer(self):
        """Правильна відповідь"""
        return self._right_answer

    @right_answer.setter
    def right_answer(self, right_answer):
        """Правильна відповідь"""
        self._right_answer = right_answer

    @property
    def is_new_game(self):
        """Чи нова гра?"""
        return self._is_new_game

    @is_new_game.setter
    def is_new_game(self, is_new_game):
        """Чи нова гра?"""
        self._is_new_game = is_new_game
