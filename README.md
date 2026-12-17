# 7 Up 7 Down 🎲

A simple interactive **7 Up 7 Down** dice-guessing game built with Python and [Streamlit](https://streamlit.io/).

## How the Game Works

1. Two standard 6-sided dice are rolled on each turn.
2. Before rolling, choose your guess for the sum of the two dice:
   - **`up`** — sum is greater than 7 (`> 7`)
   - **`down`** — sum is less than 7 (`< 7`)
   - **`exact`** — sum is exactly 7 (`== 7`)
3. Click **`roll dice`** to roll both dice and see whether your guess wins.

## Project Structure

```text
7_up_7/
├── play.py           # Main Streamlit application
├── requirements.txt  # Python dependencies
├── .gitignore        # Git ignore rules
└── README.md         # Project documentation
```

## Prerequisites

- Python 3.8+
- `streamlit`

## Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/manthandchauhan109-arch/7_up_7.git
   cd 7_up_7
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**
   ```bash
   streamlit run play.py
   ```

4. Open the local URL shown in the terminal (usually `http://localhost:8501`) in your browser.

## Code Overview (`play.py`)

- `roll_dice()`: Uses `random.randint(1, 6)` to simulate rolling two dice and returns `(dice1, dice2, dice1 + dice2)`.
- `play_7_up_7_down()`: Builds the Streamlit interface with the game rules, radio-button guess selector (`up`, `down`, `exact`), and dice roll result feedback.
