from abc import ABC, abstractmethod


class Bot(ABC):
    @abstractmethod
    def reply(self, message):
        pass

class GreetingsBot(Bot):
    def reply(self, message):
        message = message.lower()
        if message in ["hi", "hello", "salam"]:
            return "Hi, How can I help you today"
        else:
            return "I only handle Greetings"

        
class FAQBot(Bot):
    def __init__(self):
        self.__faq = {
          "services": "(Estimating, Take-off, Architecture)",
          "time": "(Average time will be 2 to 3 working days)",
          "rate": "(First you have to share the Plans of your work after reviewing them we will let you know the exact quote for your work)",
          "location": "(We are located in Chicago, IL)"
      }        

    def reply(self, message):
        message = message.lower()
        return self.__faq.get(message,"Sorry, I don't know the answer")     

    def add_question(self, question, answer):
        if question.strip() == "" or answer.strip() == "":
            print("The question and answer cannot be empty")
        else:
           self.__faq[question.lower().strip()] = answer





bots = [GreetingsBot(), FAQBot()]

for b in bots:
    print(type(b).__name__, "->", b.reply(input("How can I help you:")))


b = FAQBot()
b.add_question("Discount", "10% discount for repeat clients")
print(b.reply("discount"))
b.add_question("", "x")    
		





