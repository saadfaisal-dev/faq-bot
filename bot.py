faq = {
    "services": "(Estimating, Take-off, Architecture)",
    "time": "(Average time will be 2 to 3 working days)",
    "rate": "(First you have to share the Plans of your work after reviewing them we will let you know the exact quote for your work)"
}

while True:
   quest = input("What do you wanna ask?:").lower()
   if quest == "bye":
      print("Good Bye, Have a good Day")
      break
   print(faq.get(quest, "Sorry, I don't know the answer"))

