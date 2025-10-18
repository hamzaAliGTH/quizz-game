questions = ("1. In what year did the Great October Socialist Revolution take place?"
             ,"2. What is the largest lake in the world?"
             ,"3. Which planet in the solar system is known as the “Red Planet”?"
             ,"4. Who wrote the novel “War and Peace”?"
             ,"5. What is the capital of Japan?")

#OPTIONS
options = ((" A: 1917", " B: 1923", " C: 1914", " D: 1920"),
           (" A: Caspian Sea", " B: Baikal" , " C: Lake Superior" , " D: Ontario"), (" A: Venus"," B: Earth"," C: Mars"," D: Jupiter"),
           (" A: Anton Chekhov"," B: Fyodor Dostoevsky"," C: Leo Tolstoy"," D: Ivan Turgenev"),
           (" A: Beijing"," B: Tokyo"," C: Seoul"," D: Islamabad"))

#ANSWERS
answers =("A","B","C","C","B")
score = 0
questNUM = 0
guesses = []
#LOGIC
for question in questions:
    print("\n\t<----------------------------->\n")
    print(question)
    for option in options[questNUM]:
        print(option)
    guess = input("Enter Options (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[questNUM]:
     print("Correct!")
     score+=1
    else:
     print("Incorrect")
     print(f"{answers[questNUM]} is the correct answer")
    questNUM += 1
percentage = int(score/len(questions)*100)
print("<------------------->")
print("\tRESULT")
print("<------------------->")
print(f"Your score is {score}/5 {percentage}%")
