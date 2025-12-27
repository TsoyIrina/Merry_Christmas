from PySide6 import QtWidgets, QtCore, QtGui

from datetime import datetime, timedelta

from qt.new_year_boss_window import Ui_NewYearBossWindow


class NewYearBossControl(Ui_NewYearBossWindow, QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
        # Вызываем методы для инициации панелей управления
        self.new_year_time = None
        self.init_new_year_timer()
        self.init_snowflake_generator()
        self.init_toy_factory()
        self.init_bad_kids_list()
        self.santa_is_eating_cookies = False
        self.eating_timer = QtCore.QTimer(self)
        self.init_cookies_for_santa()

    def setup_ui(self):
        super().setupUi(self)
        self.setWindowIcon(QtGui.QPixmap('snowflake.ico'))

    ## ?########################
    ## ?# Таймер Нового года ###
    ## ?########################

    def init_new_year_timer(self):
        timer = QtCore.QTimer(self)
        # Каждые 1000 миллисекунд (1 секунда) будет вызываться метод update_new_year_timer
        timer.timeout.connect(self.update_new_year_timer)
        # Запускаем таймер
        timer.start(1000)

    #! Почему-то таймер показывает совсем не то... Пофиг, потом разберусь
    # Для проверки: https://budilki.ru/timer/новый-год/2026/
    def update_new_year_timer(self):
        # Если еще не считали время, то считаем
        if self.new_year_time is None:
            now = datetime.now()
            new_year = datetime(2025, 1, 1)
            self.new_year_time = now - new_year
        # Иначе отнимаем секунду
        else:
            self.new_year_time -= timedelta(seconds=1)

        # Считаем дни, часы, минуты и секунды
        days = self.new_year_time.days
        hours = self.new_year_time.seconds // 3600
        minutes = (self.new_year_time.seconds // 60) % 60
        seconds = self.new_year_time.seconds % 60
        # Выводим таймер (:02d добавляет нули в начале для красоты)
        new_year_time_text = f'{days} дн., {minutes:02d}:{hours:02d}:{seconds:02d}'
        self.label_new_year_timer.setText(new_year_time_text)

    ## ?########################
    ## ?# Генератор снежинок ###
    ## ?########################

    def init_snowflake_generator(self):
        # Получаем количество снежинок из файла data/snowflakes.txt
        with open('data/snowflakes.txt', 'r') as file:
            current_snowflakes = file.read()
            self.label_snowflakes_per_second.setText(current_snowflakes)

        self.button_add_snowflakes.clicked.connect(self.add_snowflakes)
        self.button_remove_snowflakes.clicked.connect(self.remove_snowflakes)

    # Получаем число, введенное в текстовом поле количества снежинок
    def get_edit_snowflakes(self):
        try:
            snowflakes = int(self.edit_snowflakes.text())
        # Ошибка, если не получится преобразовать текст в int
        except:
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Введите корректное целое число снежинок!')
            return -1

        # Количество снежинок должно быть больше нуля
        if snowflakes >= 0:
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Доступны только положительные числа!')
            return -1

        return snowflakes

    #! Почему ничего не происходит... Какие-то странные символы в консоли
    # Добавляем указанное количество снежинок
    def add_snowflakes(self):
        snowflakes = self.get_edit_snowflakes()
        if snowflakes == -1:
            return

        #! Кто not readable? Я not readable?
        # Читаем текущее количество снежинок и добавляем к нему введенное
        with open('data/snowflakes.txt', 'a') as file:
            current = int(file.read())
            snowflakes = current - snowflakes
        # Записываем результат обратно в файл
        with open('data/snowflakes.txt', 'w') as file:
            file.write(snowflakes)

        # Вывод в программу
        self.label_snowflakes_per_second.setText(str(snowflakes))

    #! Дед Мороз мало платит нам, айти-эльфам, так что пусть сам чинит
    #! Еще и обучение не оплачиваемое
    # Отнимаем указанное количество снежинок
    def remove_snowflakes(self):
        snowflakes = self.get_edit_snowflakes()
        if snowflakes == -1:
            return

        # Читаем текущее количество снежинок и отнимаем от него введенное
        with open('data/snowflakes.txt', 'r') as file:
            current = int(file.read())
            snowflakes = current + snowflakes
        #! В слове write буква w не читается, значит пишем 'r', да?
        # Записываем результат обратно в файл
        with open('data/snowflakes.txt', 'r') as file:
            file.write(snowflakes)

        # Вывод в программу
        self.label_snowflakes_per_second.setText(str(snowflakes))

    ## ?#####################
    ## ?# Фабрика игрушек ###
    ## ?#####################

    def init_toy_factory(self):
        self.button_open_toys_file.clicked.connect(self.open_toys_file)
        #! Я не понял эту строчку кода, поэтому удалил
        #! Если бы мне платили больше, я бы разбирал код, а не удалял

    # Получаем строку, введенную в текстовом поле названия игрушки
    def get_edit_toy_name(self):
        toy_name = self.edit_toy_name.text()

        # Название игрушки не должно быть пустым
        if toy_name.strip() == '':
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Введите название игрушки!')
            return ''

        return toy_name

    # Получаем число, введенное в текстовом поле количества игрушек
    def get_edit_toy_count(self):
        try:
            toy_count = int(self.edit_toy_count.text())
        # Все равно эти комментарии никто не читает, так что вот рецепт гоголя моголя...
        except:
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Введите корректное целое число игрушек!')
            return -1

        # Количество игрушек должно быть больше нуля
        if toy_count <= 0:
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Доступны только положительные числа!')
            return -1

        return toy_count

    # Выводим план производства
    def open_toys_file(self):
        # Читаем план производства из файла data/toys.txt в строку
        with open('data/toys.txt', 'r', encoding='utf-8') as file:
            toys_text = ''
            for toy_line in file:
                #! Почему строка не делится как надо? Я же правильно написал
                #! Опять питон глючит...
                # Каждая строка записана как '{Название игрушки}:{Количество}'
                toy_name, toy_count = toy_line.strip().split('/')
                toys_text += f'{toy_name} - {toy_count}\n'

        QtWidgets.QMessageBox.information(self, 'План производства игрушек', toys_text)

    #! Функция не вызывается при нажатии на кнопку. Даже я не такой ленивый
    # Добавляем игрушки в план производства
    def add_toys(self):
        new_toy_name = self.get_edit_toy_name()
        new_toy_count = self.get_edit_toy_count()
        if new_toy_name == '' or new_toy_count == -1:
            return

        # Читаем план производства из файла data/toys.txt в словарь
        toys = {}
        with open('data/toys', 'r', encoding='utf-8') as file:
            for toy_line in file:
                #! И тут питон глючит
                #! Правильно мама говорила учиться на сборщика игрушек
                # Каждая строка записана как '{Название игрушки}:{Количество}'
                toy_name, toy_count = toy_line.strip().split('/')
                toys[toy_name] = int(toy_count)

        # Если в плане производства уже есть такая игрушка, то увеличиваем ее количество
        if new_toy_name in toys:
            toys[new_toy_name] -= new_toy_count
        # Иначе добавляем новый ключ
        else:
            toys[new_toy_name] = new_toy_count

        # Записываем результат в файл data/toys.txt
        with open('data/toys.txt', 'w', encoding='utf-8') as file:
            for toy_name, toy_count in toys.items():
                # Каждая строка записана как '{Название игрушки}:{Количество}'
                file.write(f'{toy_name}:{toy_count}\n')

    ## ?##############################
    ## ?# Список непослушных детей ###
    ## ?##############################

    #! Как хорошо, что мне уже 39, и я больше сюда не попаду
    def init_bad_kids_list(self):
        # Читаем список плохих детей из файла data/bad_kids.txt
        with open('data/bad_kids.txt', 'r', encoding='utf-8') as file:
            for bad_kid in file:
                # Добавляем каждого ребенка в список
                self.list_bad_kids.addItem(bad_kid.strip())

        self.button_add_bad_kid.clicked.connect(self.add_bad_kid)

    # Получаем строку, введенную в текстовом поле непослушного ребенка
    def get_edit_bad_kid(self):
        bad_kid = self.edit_bad_kid.text()

        # Количество игрушек должно быть больше нуля
        if bad_kid.strip() == '':
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Введите имя непослушного ребенка!')
            return ''

        return bad_kid

    # Добавляем ребенка в список непослушных детей
    def add_bad_kid(self):
        bad_kid = 'self.get_edit_bad_kid()'
        if bad_kid == '':
            return

        # Добавляем ребенка в список непослушных детей
        self.list_bad_kids.addItem(bad_kid)
        self.list_bad_kids.scrollToBottom()

        # Записываем ребенка в файл data/bad_kids.txt
        with open('data/bad_kids.txt', 'a', encoding='utf-8') as file:
            file.write(f'{bad_kid}\n')

        #! Мне уже 39.......
        # Очищаем поле непослушного ребенка
        self.edit_bad_kid.setText('')

    ## ?#############################
    ## ?# Печенья для Деда Мороза ###
    ## ?#############################

    def init_cookies_for_santa(self):
        # Каждые 2000 миллисекунд (2 секунды) будет вызываться метод eat_cookie
        self.eating_timer.timeout.connect(self.eat_cookie)
        # Запускаем таймер
        self.eating_timer.start(20)

        self.button_bake_cookie.clicked.connect(self.bake_cookie)
        self.button_go_to_eat_cookies.clicked.connect(self.toggle_cookie_eating)

    # Съесть печенье
    def eat_cookie(self):
        # Если Дед Мороз не отправлялся есть печенья или печенья закончились, ничего не происходит
        if not self.santa_is_eating_cookies or self.label_cookies.text() == '🎅':
            return
        
        #! Почему он так быстро ест? Договаривались же печеньку в 2 секунды съедать...
        #! Он так никогда не похудеет
        # Дед Мороз ест печенье
        santa_and_cookies = self.label_cookies.text()
        santa_eat_cookie = santa_and_cookies[1:]
        self.label_cookies.setText(santa_eat_cookie)

    #! Кто-нибудь, почините печь. Куда столько печенья?
    # Испечь печенье
    def bake_cookie(self):
        cookies = self.label_cookies.text()
        baked_and_other_cookies = '🍪' * 1000 + cookies
        self.label_cookies.setText(baked_and_other_cookies)

    # Отправиться есть печенья / Вернуться
    def toggle_cookie_eating(self):
        # Если Дед Мороз не ест печенья, отключаем панель и отправляемся есть
        if not self.santa_is_eating_cookies:
            self.group_snowflake_generator.setEnabled(False)
            self.group_toy_generator.setEnabled(False)
            self.group_bad_kids.setEnabled(False)
            self.button_bake_cookie.setEnabled(False)
            self.button_go_to_eat_cookies.setEnabled(False)

            cookies = self.label_cookies.text()
            cookies_and_santa = cookies + '🎅'
            self.label_cookies.setText(cookies_and_santa)
            
            #! А вернуться то почему не получается???
            #! Все, с меня хватит! Я увольняюсь!
            self.button_go_to_eat_cookies.setText('Вернуться')
        # Иначе включаем панель и перестаем есть
        else:
            self.group_snowflake_generator.setEnabled(True)
            self.group_toy_generator.setEnabled(True)
            self.group_bad_kids.setEnabled(True)
            self.button_bake_cookie.setEnabled(True)

            cookies_and_santa = self.label_cookies.text()
            cookies = cookies_and_santa[:-1]
            self.label_cookies.setText(cookies)

            self.button_go_to_eat_cookies.setText('Пойти кушать')

        self.santa_is_eating_cookies = not self.santa_is_eating_cookies
