
import random
import string
import streamlit as st

st.set_page_config(
    page_title="Hangman Game",
    page_icon="🎮",
    layout="centered"
)

#difficulty set (grouping)
words = {
    "Easy": [
        "apple", "house", "water", "train",
        "chair", "bread", "plant"
    ],
    "Medium": [
        "python", "football", "computer",
        "database", "network", "keyboard"
    ],
    "Hard": [
        "algorithm", "intelligence", "encryption",
        "programming", "architecture", "recursion"
    ]
}

hangman_stages = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

MAX_ATTEMPTS = 6

def start_game(difficulty):
    """Select a new word and reset the game."""
    st.session_state.word = random.choice(words[difficulty])
    st.session_state.guessed_letters = []
    st.session_state.attempts = MAX_ATTEMPTS
    st.session_state.finished = False
    st.session_state.result = ""
    st.session_state.message = ""


def display_word():
    """Reveal correctly guessed letters."""
    return " ".join(
        letter.upper() if letter in st.session_state.guessed_letters
        else "_"
        for letter in st.session_state.word
    )


def check_guess(letter):
    """Check the selected letter and update the game."""
    if st.session_state.finished:
        return

    if letter in st.session_state.guessed_letters:
        return

    st.session_state.guessed_letters.append(letter)

    if letter in st.session_state.word:
        st.session_state.message = f"Correct! '{letter.upper()}' is in the word."
    else:
        st.session_state.attempts -= 1
        st.session_state.message = f"'{letter.upper()}' is not in the word."

    # Check whether the player has guessed the word
    if all(
        letter in st.session_state.guessed_letters
        for letter in st.session_state.word
    ):
        st.session_state.finished = True
        st.session_state.result = "won"
        st.session_state.wins += 1

    elif st.session_state.attempts == 0:
        st.session_state.finished = True
        st.session_state.result = "lost"
        st.session_state.losses += 1


# Initialise the scoreboard
if "wins" not in st.session_state:
    st.session_state.wins = 0
    st.session_state.losses = 0


# Sidebar settings
st.sidebar.header("Game Settings")

difficulty = st.sidebar.selectbox(
    "Select difficulty",
    ["Easy", "Medium", "Hard"],
    index=1
)

if "word" not in st.session_state:
    start_game(difficulty)

if st.sidebar.button("Start New Game", use_container_width=True):
    start_game(difficulty)

if st.sidebar.button("Reset Scoreboard", use_container_width=True):
    st.session_state.wins = 0
    st.session_state.losses = 0

st.sidebar.divider()

st.sidebar.subheader("How to Play")
st.sidebar.write(
    "Guess the hidden word by selecting letters. "
    "You have six incorrect attempts before the game ends."
)

# Main game interface
st.title("🎮 Hangman")
st.caption("A classic word guessing game built using Python and Streamlit.")

col1, col2, col3 = st.columns(3)

col1.metric("Wins", st.session_state.wins)
col2.metric("Losses", st.session_state.losses)
col3.metric("Attempts Left", st.session_state.attempts)

st.divider()

stage = MAX_ATTEMPTS - st.session_state.attempts
st.code(hangman_stages[stage], language="text")

st.subheader(display_word())

st.progress(st.session_state.attempts / MAX_ATTEMPTS)

if st.session_state.result == "won":
    st.success("Congratulations! You guessed the word.")
    st.balloons()

elif st.session_state.result == "lost":
    st.error(
        f"Game over! The word was "
        f"{st.session_state.word.upper()}."
    )

elif st.session_state.message:
    st.info(st.session_state.message)

# Create an interactive alphabet keyboard
st.write("### Select a letter")

alphabet = string.ascii_lowercase

for index in range(0, len(alphabet), 7):
    columns = st.columns(7)

    for column, letter in zip(columns, alphabet[index:index + 7]):
        column.button(
            letter.upper(),
            key=f"letter_{letter}",
            on_click=check_guess,
            args=(letter,),
            disabled=(
                letter in st.session_state.guessed_letters
                or st.session_state.finished
            ),
            use_container_width=True
        )


if st.session_state.guessed_letters:
    guessed = ", ".join(
        letter.upper()
        for letter in st.session_state.guessed_letters
    )
    st.caption(f"Letters used: {guessed}")

st.divider()

st.caption("Mohsin Raza | Arden University")

