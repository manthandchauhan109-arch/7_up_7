import random
import streamlit as st

def roll_dice():
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    return dice1, dice2, dice1 + dice2

def play_7_up_7_down():
    st.title("welcome to 7 up 7 down! ")
    st.write("""
    **rules:**
    1. guess whether the sum of tow dice will be:
        - 'up' (greather than 7)
        - 'down' (less than 7)
        - 'exact' (exactly 7).
    2. type your guess and click to roll the dice!
    """)
    
    # unique key for the guess radio button
    guess = st.radio("enter your guess:",("up","down","exact"), key="guess_radio")
    
    if st.button("roll dice"):
        dice1, dice2, totle = roll_dice()
        st.write(f"\nthe dice rolls are: {dice1} and {dice2}. totle = {totle}.")
        
        if totle > 7 and guess == "up":
            st.success("you guessed right! it's 7 up")
        elif totle < 7 and guess == "down":
            st.success("you guessed right! it's 7 down!")
        elif totle == 7 and guess == "exact":
            st.success("you guessed right! it's exactly 7!")
        else:
            st.error("oops! better luck next time")

if __name__ == "__main__":
    play_7_up_7_down()
    
