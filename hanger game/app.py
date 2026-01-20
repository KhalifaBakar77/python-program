from flask import Flask, render_template, request
import random

app = Flask(__name__)

words = ["python", "computer", "program", "science", "coding"]

# Global game state (for learning purpose)
secret_word = random.choice(words)
display_word = ["_"] * len(secret_word)
guessed_letters = []
wrong_guesses = 0
max_guesses = 6
score = 0


@app.route("/", methods=["GET", "POST"])
def index():
    global secret_word, display_word, guessed_letters
    global wrong_guesses, score

    message = ""

    if request.method == "POST":
        guess = request.form.get("letter").lower()

        if guess in guessed_letters:
            message = "Letter already guessed!"
        else:
            guessed_letters.append(guess)

            if guess in secret_word:
                score += 10
                for i in range(len(secret_word)):
                    if secret_word[i] == guess:
                        display_word[i] = guess
                message = "Correct guess!"
            else:
                wrong_guesses += 1
                score -= 5
                message = "Wrong guess!"

    # Win condition
    if "_" not in display_word:
        message = "🎉 You won! Starting new game."
        reset_game()

    # Lose condition
    if wrong_guesses >= max_guesses:
        message = f"💀 Game Over! Word was {secret_word}"
        reset_game()

    return render_template(
        "index.html",
        word=" ".join(display_word),
        guessed=", ".join(guessed_letters),
        chances=max_guesses - wrong_guesses,
        score=score,
        message=message
    )


def reset_game():
    global secret_word, display_word, guessed_letters, wrong_guesses
    secret_word = random.choice(words)
    display_word = ["_"] * len(secret_word)
    guessed_letters = []
    wrong_guesses = 0


if __name__ == "__main__":
    app.run(debug=True)
