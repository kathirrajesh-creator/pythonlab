
quiz = [
    {
        "question": "What is the output of print(2 + 3 * 4)?",
        "options": ["14", "20", "24", "9"],
        "answer": "14"
    },

    {
        "question": "What is the output of print(6 + 7 * 5)",
        "options": ["37", "25", "41", "43"],
        "answer": "41"
    },

    {
        "question": "What is the output of print(8 + 6*9)",
        "options": ["68", "62", "66", "70"],
        "answer": "62"
    },
    
    {
        "question": "What is the output of print(9 + 4*7)",
        "options": ["37", "26", "36", "35"],
        "answer": "37"
    }
]
score=0
for item in quiz:
    print(item["question"])
    print(item["options"])
    ans=input("The answer is: ")
    if ans==item["answer"]:
        print("Your answer is correct!")
        score=score+1
    else:
        print("Your answer is incorrect!")
print("Your final score is equal to:",score)