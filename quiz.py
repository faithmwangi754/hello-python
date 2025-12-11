from problem import questions, options, answers 


def run_quiz():
    global score
    global guesses

    score=0    
    question_num=0
    guesses=[]

    for question in questions:
        print(question)
        for option in options[question_num]:
            print(option)
        
        guess=input("Enter your answer (A, B, C, D): ").upper()
        guesses.append(guess)
        
        
        if guess== answers[question_num]:
            score +=1
            print("Correct!")
        else:
            print("Incorrect!")
            print(f"{answers[question_num]} is the correct answer.")

        question_num +=1
            
if __name__ == "__main__":
    run_quiz()


print("RESULTS:")

print("Answers: ", end="")

for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()


percentage_score= int(score/len(questions)*100)
print(f"Your score is: {percentage_score}%")
