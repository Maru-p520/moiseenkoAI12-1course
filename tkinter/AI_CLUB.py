import tkinter as tk

window = tk.Tk() # Создание окна приложения
window.title('AI CLUB')
window.geometry('600x800')
window.config(background='black')

def show_message():
    message = user_name.get()
    message2 = age.get()
    message3 = ai.get()
    if message == '':
        label2.config(text='Заполните все поля',
                        fg='#CD5C5C')
    elif message2 == '':
        label2.config(text='Заполните все поля',
                            fg='#CD5C5C')
    elif message3 == '':
        label2.config(text='Заполните все поля',
                    fg='#CD5C5C')
    else:
        label2.config(text=f'''АНКЕТА ПРИНЯТА! 
    Имя: {message} 
    Возраст: {message2} 
    Область ИИ: {message3}''',
                    fg='#3CB371') 

def reset():
    user_name.delete(0, tk.END)
    user_name.config(text='')
    age.delete(0, tk.END)
    age.config(text='')
    ai.delete(0, tk.END)
    ai.config(text='')

welcome_label = tk.Label(window, text='AI CLUB',
                        font=('Arial', 30, 'bold'),
                        background='black',
                        foreground='#6A5ACD',
                        padx=10,
                        pady=10)
welcome_label.pack()

label = tk.Label(window, text='Анкета участника',
                    font=('Arial', 14),
                    background='black',
                    foreground='Gainsboro',
                    pady=10)
label.pack()

user_label = tk.Label(window, text='Ваше имя',
                    font=('Arial', 16),
                    background='black',
                    foreground='Gainsboro',
                    padx=10,
                    pady=10)
user_label.pack()

user_name = tk.Entry(window, width=50,
                    background="#434343",
                    foreground='Gainsboro',
                    font=('Arial', 13))
user_name.pack(pady=10)

age_label = tk.Label(window, text='Ваш возраст',
                    font=('Arial', 16),
                    background='black',
                    foreground='Gainsboro',
                    padx=10,
                    pady=10)
age_label.pack()

age = tk.Entry(window, width=50,
                background="#434343",
                foreground='Gainsboro',
                font=('Arial', 13))
age.pack(pady=10)

ai_label = tk.Label(window, text='Интересующая область ИИ',
                    font=('Arial', 16),
                    background='black',
                    foreground='Gainsboro',
                    padx=10,
                    pady=10)
ai_label.pack()

ai = tk.Entry(window, width=50,
                background="#434343",
                foreground='Gainsboro',
                font=('Arial', 13))
ai.pack(pady=10)

label2 = tk.Label(window, text='Заполните анкету и нажмите кнопку',
                    font=('Arial', 10),
                    background="#2D265A",
                    foreground="#7262DA",
                    width=25,
                    pady=10,
                    padx=10)
label2.pack(pady=10)

send_btn = tk.Button(window, text='ОТПРАВИТЬ АНКЕТУ',
                    font=('Arial', 13),
                    background='#6A5ACD',
                    fg="white",
                    width=30,
                    command=show_message)
send_btn.pack(pady=10)

reset_btn = tk.Button(window, text='Очистить поля',
                    font=('Arial', 13),
                    width=30,
                    background="#434343",
                    fg='Gainsboro',
                    command=reset)
reset_btn.pack(pady=10)

window.mainloop() # Зацикливает приложение