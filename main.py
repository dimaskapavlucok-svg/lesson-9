import tkinter as tk

bomb = 100
score = 0
press_return = True

root = tk.Tk()
root.title("Game")
root.geometry("600x600+500+400")

# Іконка (перевірка, щоб не падало)
try:
    root.iconbitmap("bomb.ico")
except:
    pass

# Написи
label = tk.Label(root, text='Press [Enter] to start the game', font=('Comic Sans MS', 12))
label.pack(pady=10)

fuse_label = tk.Label(root, text=f'Fuse: {bomb}', font=('Comic Sans MS', 14))
fuse_label.pack()

score_label = tk.Label(root, text=f'Score: {score}', font=('Comic Sans MS', 14))
score_label.pack()

# Зображення (перевірка)
try:
    img_1 = tk.PhotoImage(file="1.gif")
    img_2 = tk.PhotoImage(file="2.gif")
    img_3 = tk.PhotoImage(file="3.gif")
    img_4 = tk.PhotoImage(file="4.gif")
except:
    img_1 = img_2 = img_3 = img_4 = None

bomb_label = tk.Label(root, image=img_1)
bomb_label.pack(pady=10)

# Функції
def update_display():
    global bomb, score
    if bomb >= 80 and img_1:
        bomb_label.config(image=img_1)
    elif 50 <= bomb < 80 and img_2:
        bomb_label.config(image=img_2)
    elif 0 < bomb < 50 and img_3:
        bomb_label.config(image=img_3)
    elif img_4:
        bomb_label.config(image=img_4)

    fuse_label.config(text=f'Fuse: {bomb}')
    score_label.config(text=f'Score: {score}')
    if not press_return:
        fuse_label.after(100, update_display)

def is_alive():
    global bomb, press_return
    if bomb <= 0:
        bomb = 0
        label.config(text='💥 Bang! Game Over! 💥')
        press_return = True
        return False
    return True

def update_bomb():
    global bomb
    if is_alive():
        bomb -= 5
        fuse_label.after(400, update_bomb)

def update_score():
    global score
    if is_alive():
        score += 1
        score_label.after(3000, update_score)

def start(event):
    global press_return
    if press_return:
        label.config(text='')
        press_return = False
        update_bomb()
        update_score()
        update_display()
def press_s(event):
    global bomb
    if is_alive():
        bomb += 1

def click():
    global bomb
    if is_alive():
        bomb += 1  # натискання збільшує бомбу

# Кнопка
click_button = tk.Button(root, text='Click me', bg='black', fg='white', width=15, font=('Comic Sans MS', 14), command=click)
click_button.pack(pady=10)

# Клавіша Enter
root.bind('<Return>', start)
root.bind('s', press_s)

root.mainloop()