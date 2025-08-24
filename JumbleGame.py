from tkinter import *
import random
from tkinter import messagebox

window = Tk()
window.title("Jumbled Word Game")
window.geometry("500x500+500+150")
window.configure(background="black")

words = ["apple", "mango", "banana", "achieve", "kolkata", "evening", "servant", "receiver",
    "london", "ferrari", "hollow", "horror", "master", "morning", "bottle", "pen", 
    "router", "copy", "narrow", "wide", "dive", "love", "block", "rights", "simple",
    "deaf", "single", "knight", "hope"]
jumbled_words = ["plpae", "gnoam", "annaba", "hvecaie", "kktlaoa", "gneinve", "esvrant", "rievecer",
    "londno", "rrraife", "wllhao", "ohrorr", "mtsaer", "mrnoing", "ltbtoe", "enp",
    "ruoter", "pcoy", "rronaw", "wdie", "eivd", "elvo", "klboc", "rgihts", "pmlise",
    "dfea", "glisne", "ghtnki", "opeh"]

correct_answers = 0
total_attempts = 0
score_text = ""

def default():
    global rand_index
    rand_index = random.randrange(0, len(jumbled_words)-1)
    l2.config(text=jumbled_words[rand_index])

def reset():
    global rand_index, jumbled_words, words
    rand_index = random.randrange(0, len(jumbled_words)-1)

    l2.config(text=jumbled_words[rand_index])
    e1.delete(0,END)

def check():
    global correct_answers, score_text, total_attempts, rand_index, words
    answer = e1.get()
    if words[rand_index] == answer:
        messagebox.showinfo(title="Congratulations", Text = "You got it right.")
        correct_answers += 1
    else:
        messagebox.showinfo(title="Incorrect", Text = "You got it wrong.")
    total_attempts += 1
    score_text = "Score: " + str(correct_answers) + "/" + str(total_attempts)
    l3.config(text=score_text)
    reset()

l1 = Label(window, text = "Jumbled Word Game", font = ("Verdana, 28"), bg = "black", fg = "white")
l1.pack(pady=5)

l2 = Label(window, font = ("Verdana, 28"), bg = "black", fg = "white")
l2.pack(pady=30, ipady = 10, ipadx = 10)

l3 = Label(window, font = ("Verdana, 20"), bg = "black", fg = "white")
l3.pack(side=LEFT, padx = 10, pady = 10)

answerbox = StringVar()

e1 = Entry(window, font = ("Verdana, 20"), textvariable=answerbox)
e1.pack(ipady = 5, ipadx = 5)

b1 = Button(window, text="Check", font = ("Comic Sans MS", 20), bg = "gray", fg = "green", width = 10, relief = GROOVE, command = check)
b1.pack(pady = 40)

b2 = Button(window, text="Reset", font = ("Comic Sans MS", 20), bg = "light gray", fg = "yellow", width = 10, relief = GROOVE, command = reset)
b2.pack()

default()
window.mainloop()