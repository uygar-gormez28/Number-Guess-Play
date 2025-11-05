import random

random_number=random.randint(1,100) #1 ile 100 arası ratgele sayı üret
remaining_attempts=7 # 5 deneme hakkı
score=100 #başlangıç puanı
attempt_count=0 #deneme sayısı

print("Guess a number between 1 and 100")
print(f"your starting scrote is {score} " )

while (remaining_attempts>0):
     guess=int(input("Your Guess? ") )
     if(guess<1 or guess>100):
         print("Please! Guess a number between 1 and 100")
         continue
     attempt_count+=1
     if(guess==random_number):
            print(f"Congratulations! You guessed the number {random_number} in {attempt_count} attempts.")
            print(f"Your final score is {score}")
            break
     elif(guess<random_number):
         print("Try a larger number ")
     else:
         print("Try a smaller number")
         remaining_attempts-=1
         score-=20
     if(remaining_attempts>0): 
         print(f"You have {remaining_attempts} attempts left. Your current score is {score}")  
     else:
         print("Unfortunately, you've used all your attempts.") 
         print(f" your total score is {score}")
        