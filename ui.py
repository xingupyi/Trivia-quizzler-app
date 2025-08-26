THEME_COLOR = "#375362"
from tkinter import *
from quiz_brain import QuizBrain

class QuizInterface:
    
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20,pady=20, bg=THEME_COLOR)

        self.canvas = Canvas(width=300, height=250, bg="white", highlightthickness=0)
        self.canvas.grid(row=1,column=0,columnspan=2, pady=20)

        self.score_label = Label(text="Score:0", fg="white", bg=THEME_COLOR, font=("Ariel", 15))
        self.score_label.grid(row=0,column=1)

        self.qns = self.canvas.create_text(150,125,width=280, text="hellooo",font=("Ariel", 20, "italic"))

        tick_img = PhotoImage(file="quizzler-app/images/true.png")
        self.tick_b = Button(self.window, image=tick_img, highlightthickness=0, command=self.true_pressed)
        self.tick_b.grid(row=2, column=0)

        cross_img = PhotoImage(file="quizzler-app/images/false.png")
        self.cross_b = Button(self.window, image=cross_img, highlightthickness=0, command=self.false_pressed)
        self.cross_b.grid(row=2, column=1)

        self.get_next_qns()

        self.window.mainloop()
    
    def get_next_qns(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.qns, text=q_text)
        else:
            self.canvas.itemconfig(self.qns, text="You have reached the end of the quiz.")
            self.tick_b.config(state="disabled")
            self.cross_b.config(state="disabled")

    def true_pressed(self):
        is_right = self.quiz.check_answer("True")
        self.change_colour(is_right)

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.change_colour(is_right)

    def change_colour(self, is_right):
        print("DEBUG: is_right =", is_right)
        if is_right:
            self.canvas.config(bg="green")
            
        else: 
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_qns)  
    
