# import tkinter as tk

# window = tk.Tk()
# window.title('07.12.2026')
# window.geometry('800x600')
# window.config(background='beige')


# def click():
#     print("Кнопка нажата!")
#     label2.config(text='Кнопка была нажата!')

# def reset():
#     print("Нажми на кнопку")
#     button_reset.config(text='Кнопка была нажата!')
    
# label = tk.Label(window, text='08.12.2026', 
#                 background='white', 
#                 foreground='orange',
#                 font=('Arial', 26, 'bold'),
#                 padx=60,
#                 pady=20
#                 )
# label.pack(pady=20)
# label2 = tk.Label(window, text='Нажми на кнопку',
#                 font=('Arial', 26,))
# label2.pack()

# button = tk.Button(window, text='нажми на меня',
#                 font=('Arial', 26,),
#                 command=click)
# button.pack()

# button_reset = tk.Button(window, text='гррррр',
#                 font=('Arial', 26,),
#                 command=reset)
# button_reset.pack()
# window.mainloop()







import tkinter as tk
import random

window = tk.Tk()
window.title('Random project')
window.geometry('800x600')
window.resizable(False, False)
window.config(background='black')

def click():
    print("Кнопка нажата!")
    label2.config(text='Кнопка нажата!')
    
def reset():
    label2.config(text="")
    window.config(background='black')
    label2.config(background='MediumPurple',
                foreground='white')
    
def randomize():
    number = random.randint(1, 200)
    label2.config(text=number)
    color = ['black', 'white', 'blue',
            'red', 'yellow', 'green', 'purple']
    random_color = random.choice(color)
    window.config(background=random_color)
    label2.config(background=random_color)

    if random_color == 'white' or random_color == 'yellow':
        label2.config(foreground='black')
    else: 
        label2.config(foreground='white')
    print(number, color)
    
label = tk.Label(window, text="10.12.2026")
label.pack(padx=10, pady=10)
label.config(background="MediumPurple",
                    foreground="white",
                    font=("Astral", 26),
                    padx=60,
                    pady=10)

label2 = tk.Label(window, text='Текст',
                font=('Arial', 26),
                background='MediumPurple',
                foreground='white',
                padx=10,
                pady=10,
                width=20)
label2.pack()

click_button = tk.Button(window, text="нажать",
                        background="MediumPurple",
                        foreground="white",
                        font=("Arial", 16),
                        padx=10,
                        pady=10,
                        command=click)
click_button.pack(pady=10)

reset_button = tk.Button(window, text="сброс",
                        background="MediumPurple",
                        foreground="white",
                        font=("Arial", 16),
                        padx=10,
                        pady=10,
                        command=reset) 
reset_button.pack(pady=10)

button_random = tk.Button(window, text="Рандомайзер",
                        background="MediumPurple",
                        foreground="white",
                        font=("Arial", 16),
                        padx=10,
                        pady=10,
                        command=randomize) 
button_random.pack(pady=10)

window.mainloop()
