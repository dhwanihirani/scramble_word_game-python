import tkinter as tk
from tkinter import messagebox
import random, json, os, winsound

# ---------------------- SOUND HELPERS ----------------------
def play_sound(file):
    try:
        winsound.PlaySound(file, winsound.SND_FILENAME | winsound.SND_ASYNC)
    except:
        pass

def loop_music(file):
    try:
        winsound.PlaySound(file, winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC)
    except:
        pass

# ---------------------- GAME CLASS ----------------------
class WordGalaxy:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Galaxy 🌌")
        self.root.geometry("800x600")  # Bigger window
        self.root.config(bg="#1c1c3c")

        # Load words
        self.words_by_category = self.load_words()

        # Score & rounds
        self.score = 0
        self.round = 0
        self.total_rounds = 5
        self.chances = 3
        self.word = ""
        self.jumbled = ""
        self.category = ""
        self.timer_seconds = 30
        self.timer_running = False

        # Difficulty
        self.difficulty = None

        # UI Setup
        self.setup_ui()

        # Background music
        loop_music("sounds/background.wav")

    def setup_ui(self):
        self.title_label = tk.Label(self.root, text="🌌 Word Galaxy 🌌",
                                    font=("Arial Black", 28), fg="white", bg="#1c1c3c")
        self.title_label.pack(pady=20)

        self.diff_label = tk.Label(self.root, text="Select Difficulty:",
                                   font=("Arial", 14), fg="white", bg="#1c1c3c")
        self.diff_label.pack(pady=10)

        self.diff_var = tk.StringVar(value="Easy")
        for level in ["Easy", "Medium", "Hard"]:
            tk.Radiobutton(self.root, text=level, variable=self.diff_var, value=level,
                           font=("Arial", 12), fg="white", bg="#1c1c3c", selectcolor="#333").pack()

        self.start_btn = tk.Button(self.root, text="Start Game", command=self.start_game,
                                   font=("Arial", 14), bg="#4CAF50", fg="white", width=15)
        self.start_btn.pack(pady=20)

    def load_words(self):
        if not os.path.exists("word.txt"):
            with open("word.txt", "w") as f:
                f.write("fruits:apple,banana,grape,orange,mango\n")
                f.write("animals:lion,tiger,elephant,giraffe,dog,cat\n")
                f.write("countries:india,france,germany,italy,canada,japan,china,spain\n")
                f.write("sports:cricket,football,hockey,tennis,golf,volleyball\n")
                f.write("movies:sholay,dangal,pk,lagaan,3idiots,chakdeindia,queen,barfi,zindaginamilegidobara,yehjawaanihaiDeewani,\n")

        words_by_category = {}
        with open("word.txt", "r") as f:
            for line in f:
                if ":" in line:
                    category, words = line.strip().split(":")
                    words_by_category[category] = words.split(",")
        return words_by_category

    def start_game(self):
        self.difficulty = self.diff_var.get()
        self.score = 0
        self.round = 0
        self.new_round()

    def pick_word(self):
        if self.difficulty == "Easy":
            pool = [("fruits", w) for w in self.words_by_category["fruits"]] + \
                   [("animals", w) for w in self.words_by_category["animals"]]
        elif self.difficulty == "Medium":
            pool = [("sports", w) for w in self.words_by_category["sports"]] + \
                   [("movies", w) for w in self.words_by_category["movies"]]
        else:
            pool = [("countries", w) for w in self.words_by_category["countries"]]
        return random.choice(pool)

    def new_round(self):
        if self.round >= self.total_rounds:
            self.end_game()
            return

        self.round += 1
        self.chances = 3
        self.category, self.word = self.pick_word()
        self.jumbled = "".join(random.sample(self.word, len(self.word)))
        self.timer_seconds = 30
        self.timer_running = True

        for widget in self.root.winfo_children():
            widget.destroy()

        self.title_label = tk.Label(self.root,
                                    text=f"Word Galaxy 🌌 - Round {self.round}/{self.total_rounds}",
                                    font=("Arial Black", 22), fg="white", bg="#1c1c3c")
        self.title_label.pack(pady=10)

        self.category_label = tk.Label(self.root,
                                       text=f"Category: {self.category.title()}",
                                       font=("Arial", 16), fg="cyan", bg="#1c1c3c")
        self.category_label.pack(pady=5)

        self.jumble_label = tk.Label(self.root, text=f"Unscramble: {self.jumbled}",
                                     font=("Arial", 22), fg="yellow", bg="#1c1c3c")
        self.jumble_label.pack(pady=20)

        self.entry = tk.Entry(self.root, font=("Arial", 16))
        self.entry.pack(pady=10)

        btn_frame = tk.Frame(self.root, bg="#1c1c3c")
        btn_frame.pack(pady=10)

        self.submit_btn = tk.Button(btn_frame, text="Submit", command=self.check_answer,
                                    font=("Arial", 14), bg="#2196F3", fg="white", width=12)
        self.submit_btn.grid(row=0, column=0, padx=5)

        self.reshuffle_btn = tk.Button(btn_frame, text="Reshuffle", command=self.reshuffle_word,
                                       font=("Arial", 14), bg="#9C27B0", fg="white", width=12)
        self.reshuffle_btn.grid(row=0, column=1, padx=5)

        self.next_btn = tk.Button(btn_frame, text="Next Round", command=self.new_round,
                                  font=("Arial", 14), bg="#FF9800", fg="white", width=12)
        self.next_btn.grid(row=0, column=2, padx=5)

        self.feedback = tk.Label(self.root, text="", font=("Arial", 14),
                                 fg="white", bg="#1c1c3c")
        self.feedback.pack(pady=10)

        self.chance_label = tk.Label(self.root, text=f"Chances left: {self.chances}",
                                     font=("Arial", 14), fg="orange", bg="#1c1c3c")
        self.chance_label.pack()

        self.score_label = tk.Label(self.root, text=f"Score: {self.score}",
                                    font=("Arial", 14), fg="lightgreen", bg="#1c1c3c")
        self.score_label.pack()

        self.timer_label = tk.Label(self.root, text=f"Time left: {self.timer_seconds}s",
                                    font=("Arial", 14), fg="red", bg="#1c1c3c")
        self.timer_label.pack(pady=5)

        self.update_timer()

    def reshuffle_word(self):
        self.jumbled = "".join(random.sample(self.word, len(self.word)))
        self.jumble_label.config(text=f"Unscramble: {self.jumbled}")

    def update_timer(self):
        if not self.timer_running:
            return
        if self.timer_seconds <= 0:
            self.feedback.config(text=f"⏳ Time's up! Word was: {self.word}", fg="red")
            self.root.after(2000, self.new_round)
            return
        self.timer_label.config(text=f"Time left: {self.timer_seconds}s")
        self.timer_seconds -= 1
        self.root.after(1000, self.update_timer)

    def check_answer(self):
        guess = self.entry.get().lower()
        if guess == self.word:
            play_sound("sounds/correct.wav")
            self.score += 10
            self.feedback.config(text="✅ Correct!", fg="lightgreen")
            self.timer_running = False
            self.root.after(1500, self.new_round)
        else:
            play_sound("sounds/wrong.wav")
            self.chances -= 1
            if self.chances == 0:
                self.feedback.config(text=f"❌ Out of chances! Word was: {self.word}", fg="red")
                self.timer_running = False
                self.root.after(2000, self.new_round)
            else:
                self.feedback.config(text=f"❌ Wrong! Try again.", fg="red")
                self.chance_label.config(text=f"Chances left: {self.chances}")

    def end_game(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.end_label = tk.Label(self.root, text=f"Game Over! Final Score: {self.score}",
                                  font=("Arial Black", 22), fg="white", bg="#1c1c3c")
        self.end_label.pack(pady=30)

        self.name_label = tk.Label(self.root, text="Enter your name:",
                                   font=("Arial", 14), fg="white", bg="#1c1c3c")
        self.name_label.pack(pady=10)

        self.name_entry = tk.Entry(self.root, font=("Arial", 14))
        self.name_entry.pack(pady=10)

        self.save_btn = tk.Button(self.root, text="Save Score", command=self.save_score,
                                  font=("Arial", 14), bg="#4CAF50", fg="white", width=15)
        self.save_btn.pack(pady=10)

        self.quit_btn = tk.Button(self.root, text="Quit", command=self.root.quit,
                                  font=("Arial", 14), bg="#f44336", fg="white", width=15)
        self.quit_btn.pack(pady=10)

    def save_score(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("No Name", "Please enter your name before saving!")
            return
        scores = []
        if os.path.exists("highscores.json"):
            with open("highscores.json", "r") as f:
                scores = json.load(f)
        scores.append({"name": name, "score": self.score})
        scores = sorted(scores, key=lambda x: x["score"], reverse=True)[:10]
        with open("highscores.json", "w") as f:
            json.dump(scores, f, indent=4)
        messagebox.showinfo("Saved", "Your score has been saved to Word Galaxy Leaderboard!")
        self.show_leaderboard()

    def show_leaderboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="🌌 Word Galaxy Leaderboard 🌌",
                 font=("Arial Black", 22), fg="white", bg="#1c1c3c").pack(pady=20)

        if os.path.exists("highscores.json"):
            with open("highscores.json", "r") as f:
                scores = json.load(f)
            for idx, s in enumerate(scores, start=1):
                tk.Label(self.root, text=f"{idx}. {s['name']} - {s['score']}",
                         font=("Arial", 14), fg="lightblue", bg="#1c1c3c").pack()

        tk.Button(self.root, text="Play Again", command=self.restart_game,
                  font=("Arial", 14), bg="#4CAF50", fg="white", width=15).pack(pady=20)
        tk.Button(self.root, text="Quit", command=self.root.quit,
                  font=("Arial", 14), bg="#f44336", fg="white", width=15).pack()

    def restart_game(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.setup_ui()

# ---------------------- MAIN ----------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = WordGalaxy(root)
    root.mainloop()
