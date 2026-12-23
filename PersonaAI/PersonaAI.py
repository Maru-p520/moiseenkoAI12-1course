import tkinter as tk
from functools import partial


window = tk.Tk() # Создание окна приложения
window.title('PERSONA AI')
window.geometry('600x800')
window.config(background="#282227")

welcome_label = tk.Label(window, text='Persona AI',
                        font=('Arial', 30, 'bold'),
                        background="#282227",
                        foreground="#D0B08F",
                        padx=10,
                        pady=10)
welcome_label.pack()
# окно регистрации
def show_message():
    message = nick_name.get()
    message2 = mail.get()
    message3 = password.get()
    message4 = password2.get()
    if message == '':
        label2.config(text='Вы имя забыли',
                            fg='#CD5C5C')
    elif message2 == '':
        label2.config(text='Вы забыли написать почту',
                            fg='#CD5C5C')
    elif not (message2.endswith('@gmail.com') or message2.endswith('@yandex.ru')):
        label2.config(text='Укажите почту gmail.com или yandex.ru',
                            fg='#CD5C5C')
    elif message3 == '':
        label2.config(text='А пароль где?',
                            fg='#CD5C5C')
    elif len(message3) < 8:
        label2.config(text='''Пароль должен быть не меньше 
    8 символов''',
                            fg='#CD5C5C')
    elif message4 == '':
            label2.config(text='Повторите пароль',
                            fg='#CD5C5C')
    elif message4 != message3:
        label2.config(text='Пароли не совпадают',
                            fg='#CD5C5C')
    else:
        label2.config(text='''Умница!
Запись сохранена''',
                            fg='#3CB371')
        open_profile() # ОТКРЫВАЕТ ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ

def reset():
    nick_name.delete(0, tk.END)
    nick_name.config(text='')
    mail.delete(0, tk.END)
    mail.config(text='')
    password.delete(0, tk.END)
    password.config(text='')
    password2.delete(0, tk.END)
    password2.config(text='')

label = tk.Label(window, text='Создайте учетную запись',
                    font=('Arial', 14),
                    background="#282227",
                    foreground="#9B7E6D",
                    pady=10)
label.pack()

nick_label = tk.Label(window, text='Введите ник',
                    font=('Arial', 16),
                    background="#282227",
                    foreground='#9B7E6D',
                    padx=10,
                    pady=10)
nick_label.pack()

nick_name = tk.Entry(window, width=50,
                    background="#493C3C",
                    foreground='#D0B08F',
                    font=('Arial', 13))
nick_name.pack(pady=10)

mail_label = tk.Label(window, text='Введите почту',
                    font=('Arial', 16),
                    background="#282227",
                    foreground="#9B7E6D",
                    padx=10,
                    pady=10)
mail_label.pack()

mail = tk.Entry(window, width=50,
                    background="#493C3C",
                    foreground='#D0B08F',
                    font=('Arial', 13))
mail.pack(pady=10)

password_label = tk.Label(window, text='Введите пароль',
                    font=('Arial', 16),
                    background="#282227",
                    foreground="#9B7E6D",
                    padx=10,
                    pady=10)
password_label.pack()

password = tk.Entry(window, width=50,
                    background="#493C3C",
                    foreground='#D0B08F',
                    font=('Arial', 13))
password.pack(pady=10)

password2_label = tk.Label(window, text='повторите пароль',
                    font=('Arial', 10),
                    background="#282227",
                    foreground="#9B7E6D",)
password2_label.pack()

password2 = tk.Entry(window, width=50,
                    background="#493C3C",
                    foreground='#D0B08F',
                    font=('Arial', 13))
password2.pack(pady=10)

label2 = tk.Label(window, text='''Заполните все поля ввода 
и нажмите кнопку
сохранить''',
                    font=('Arial', 10),
                    background="#282227",
                    foreground="#9B7E6D",
                    pady=10,
                    padx=10)
label2.pack(pady=10)

send_btn = tk.Button(window, text='CОХРАНИТЬ УЧЕТНУЮ ЗАПИСЬ',
                    font=('Arial', 13),
                    background="#D0B08F",
                    fg='#493C3C',
                    width=30,
                    command=show_message)
send_btn.pack(pady=10)

reset_btn = tk.Button(window, text='Очистить поля',
                    font=('Arial', 13),
                    width=30,
                    background="#9B7E6D",
                    fg='#D0B08F',
                    command=reset)
reset_btn.pack(pady=10)



# ОКНО ПРОФИЛЯ ПОЛЬЗОВАТЕЛЯ
def open_profile():
    nick = nick_name.get()
    chats = []
    last_chat = {'data': None}
    
    window.destroy()
    profile_window = tk.Tk()
    profile_window.title('Профиль')
    profile_window.geometry('600x800')
    profile_window.config(background='#282227')
    
    top_frame = tk.Frame(profile_window, background='#282227')
    top_frame.pack(anchor='nw', padx=20, pady=20)
    ava = tk.Label(top_frame, text='👤', font=('Arial', 24),
                   background='#282227', foreground='#D0B08F')
    ava.pack(side='left')
    name_label = tk.Label(top_frame, text=f'{nick}', font=('Arial', 20),
                          background='#282227', foreground='#D0B08F')
    name_label.pack(side='left', padx=10)
    
    # --- СОЗДАНИЕ НОВОГО ЧАТА ---
    def open_create_chat():
        chat_window = tk.Toplevel(profile_window)
        chat_window.title('Создать новый чат')
        chat_window.geometry('500x400')
        chat_window.config(background='#282227')
        
        chat = tk.Label(chat_window, text='Какое название чата?',
                        font=('Arial', 16), background='#282227',
                        foreground='#D0B08F')
        chat.pack(pady=20)
        
        chat_entry = tk.Entry(chat_window, width=35, background='#493C3C',
                                foreground='#D0B08F', font=('Arial', 13))
        chat_entry.pack(pady=10)
        
        bio = tk.Label(chat_window, text='Характер и краткая биография',
                                font=('Arial', 16), background='#282227',
                                foreground='#D0B08F')
        bio.pack(pady=20)
                
        bio_entry = tk.Entry(chat_window, width=35, background='#493C3C',
                                foreground='#D0B08F',
                                font=('Arial', 13))
        bio_entry.pack(pady=10)
        
        status_label = tk.Label(chat_window, text='', font=('Arial', 12),
                                background='#282227', foreground='#CD5C5C')
        status_label.pack(pady=10)
        
        def save_chat():
            name = chat_entry.get().strip()
            if name == '':
                status_label.config(text='Введите имя персонажа', fg='#CD5C5C')
            else:
                # Создаём НОВЫЙ чат с пустой историей
                new_chat = {'name': name, 'history': []}
                chats.append(new_chat)
                chat_window.destroy()
                open_chat_window(new_chat)
        
        creat = tk.Button(chat_window, text='Создать', font=('Arial', 13),
                          background='#D0B08F', fg='#282227', width=20,
                          command=save_chat)
        creat.pack(pady=10)
    
    # --- ОТКРЫТИЕ ЧАТА (теперь принимает СЛОВАРЬ) ---
    def open_chat_window(chat_data):
        # Сохраняем ссылку на этот чат как "последний открытый"
        last_chat['data'] = chat_data
        
        chat_win = tk.Toplevel(profile_window)
        chat_win.title(f'Чат: {chat_data["name"]}')
        chat_win.geometry('600x600')
        chat_win.config(background='#282227')
        
        header = tk.Label(chat_win, text=f'Персонаж: {chat_data["name"]}',
                          font=('Arial', 16), background='#282227',
                          foreground='#D0B08F', pady=10)
        header.pack()
        
        msg_frame = tk.Frame(chat_win, background='#282227')
        msg_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(msg_frame)
        scrollbar.pack(side='right', fill='y')
        
        chat_log = tk.Text(msg_frame, background='#493C3C',
                           foreground='#D0B08F', font=('Arial', 12),
                           wrap='word', state='disabled',
                           yscrollcommand=scrollbar.set)
        chat_log.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=chat_log.yview)
        
        # Настраиваем цвета для разных авторов
        chat_log.tag_config("user", foreground="#E6C2A5")
        chat_log.tag_config("char", foreground="#9B7E6D")
        
        # ВОССТАНОВЛЕНИЕ ИСТОРИИ при открытии чата
        if chat_data['history']:
            chat_log.config(state='normal')
            for author, text in chat_data['history']:
                tag = "user" if author == 'user' else "char"
                prefix = "Ты: " if author == 'user' else f'{chat_data["name"]}: '
                chat_log.insert(tk.END, f'{prefix}{text}\n', tag)
            chat_log.config(state='disabled')
            chat_log.see(tk.END)
        
        bottom_frame = tk.Frame(chat_win, background='#282227')
        bottom_frame.pack(fill='x', padx=10, pady=10)
        
        msg_entry = tk.Entry(bottom_frame, width=40, background='#493C3C',
                             foreground='#D0B08F', font=('Arial', 13))
        msg_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))
        
        def send_message():
            text = msg_entry.get().strip()
            if text == '':
                return
            # Показываем сообщение
            chat_log.config(state='normal')
            chat_log.insert(tk.END, f'Ты: {text}\n', "user")
            chat_log.config(state='disabled')
            chat_log.see(tk.END)
            msg_entry.delete(0, tk.END)
            # СОХРАНЯЕМ в историю
            chat_data['history'].append(('user', text))
        
        def send_on_enter(event):
            send_message()
        
        send_btn = tk.Button(bottom_frame, text='Отправить',
                             font=('Arial', 13), background='#D0B08F',
                             fg='#282227', width=12, command=send_message)
        send_btn.pack(side='right')
        msg_entry.bind('<Return>', send_on_enter)
      
        def on_close():
            chat_win.destroy()
        
        chat_win.protocol("WM_DELETE_WINDOW", on_close)
    
    # --- СПИСОК ВСЕХ ЧАТОВ ---
    def show_all_chats():
        chats_window = tk.Toplevel(profile_window)
        chats_window.title('Все ваши чаты')
        chats_window.geometry('500x600')
        chats_window.config(background='#282227')
        
        if len(chats) == 0:
            chat = tk.Label(chats_window, text='Тут пока пусто',
                            font=('Arial', 16), background='#282227',
                            foreground='#D0B08F')
            chat.pack(pady=50)
        else:
            for chat_data in chats:
                btn = tk.Button(chats_window, text=chat_data['name'],
                                font=('Arial', 14), background='#493C3C',
                                fg='#D0B08F', width=30,
                                command=partial(open_chat_window, chat_data))
                btn.pack(pady=5)
    
    # --- КНОПКА "ПРОДОЛЖИТЬ ЧАТ" ---
    def continue_chat():
        if last_chat['data'] is None:
            info = tk.Toplevel(profile_window)
            info.title('Нет чата')
            info.geometry('300x150')
            info.config(background='#282227')
            lbl = tk.Label(info, text='Сначала откройте или создайте чат',
                           font=('Arial', 12), background='#282227',
                           foreground='#D0B08F', wraplength=260)
            lbl.pack(pady=40)
        else:
            open_chat_window(last_chat['data'])
    
    # --- КНОПКИ ПРОФИЛЯ ---
    btn_new_chat = tk.Button(profile_window, text='Создать новый чат',
                             font=('Arial', 16), background='#493C3C',
                             fg='#D0B08F', width=30, command=open_create_chat)
    btn_new_chat.pack(pady=15)
    
    btn_all_chat = tk.Button(profile_window, text='Ваши чаты',
                             font=('Arial', 16), background='#493C3C',
                             foreground='#D0B08F', width=30,
                             command=show_all_chats)
    btn_all_chat.pack(pady=15)
    
    btn_continue = tk.Button(profile_window, text='Продолжить чат',
                             font=('Arial', 16), background='#9B7E6D',
                             foreground='#493C3C', width=30,
                             command=continue_chat)
    btn_continue.pack(pady=15)
    
    exit_btn = tk.Button(profile_window, text='Выход', font=('Arial', 14),
                         background='#6D5B57', foreground='#D0B08F',
                         width=10, command=profile_window.destroy)
    exit_btn.pack(side='bottom', anchor='se', padx=20, pady=20)
    
window.mainloop() # Зацикливает приложение
