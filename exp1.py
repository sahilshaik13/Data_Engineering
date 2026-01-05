def ask(question): 
    answer = input(question + " (yes/no): ").strip().lower() 
    return answer == "yes" 
 
print("=== Simple Medical Diagnosis Expert System ===") 
 
# Collect symptoms 
fever = ask("Do you have fever?") 
high_temp = False 
mild_fever = False 
 
if fever: 
    temp = float(input("Enter your temperature in °C: ")) 
    high_temp = temp > 38 
    mild_fever = 37 <= temp <= 38 
 
cough = ask("Do you have cough?") 
sneezing = ask("Do you sneeze frequently?") 
runny_nose = ask("Do you have a runny nose?") 
body_pain = ask("Do you have body pain?") 
sore_throat = ask("Do you have sore throat?") 
 
# Apply rules 
diagnosis = "Insufficient data" 
 
if sneezing and runny_nose: 
    diagnosis = "Common Cold" 
elif fever and body_pain and high_temp: 
    diagnosis = "Flu" 
elif sneezing and not fever: 
    diagnosis = "Allergy" 
elif sore_throat and cough and mild_fever: 
    diagnosis = "Common Cold" 
elif fever and cough and body_pain: 
    diagnosis = "Flu" 
 
print("\n=== Diagnosis Result ===") 
print("You may be suffering from:", diagnosis) 