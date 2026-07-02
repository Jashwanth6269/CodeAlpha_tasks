import random
import hangman_stages
import words

difficulty = input("Choose difficulty (Easy/Medium/Hard): ").lower()
if difficulty == "easy":
    chosen_word = random.choice(words.easy_words)
elif difficulty == "medium":
    chosen_word = random.choice(words.medium_words)
elif difficulty == "hard":
    chosen_word = random.choice(words.hard_words)
else:
    print("Invalid choice!")
lives=6
#print(chosen_word)
display=[]
for letter in range(len(chosen_word)):
    display += '_'
print(display)
game_over=False 

while not game_over:
    guessed_letter=input("guess a letter: ").lower()

    for position in range(len(chosen_word)):
        letter=chosen_word[position]

        if letter==guessed_letter:
            display[position]=guessed_letter

    print(display)

    if guessed_letter not in chosen_word:
            lives-=1  

            if lives==0:
                game_over=True
                print("YOU LOSE!")

    if'_' not in display:
        game_over=True
        print("YOU WIN!")

    print(hangman_stages.stages[6-lives])