print("WELCOME TO AI CHATBOT")
print("you can ask me basic questions and type bye to exit from the bot")
responses={
    "hello": "hi! how are you today.",
    "how are you":"im good how about you?",
    "who are you?":"i am ai assissted chatbot and your studybuddy<3",
    "motivate me":"do the things people said you cannot.",
    "i am happy":"glad to hear that",
    "python": "Python is a beginner-friendly programming language.",
    "exam": "Create a timetable and revise consistently. Don't wait for the last moment, start studying now.",
    "study": "Try the Pomodoro technique: 25 min study, 5 min break.do not scroll in that 5 min break, take a walk, talk to a friend,play with your pet etc."
    }
def getresponseofbot(userquestion):
    userquestion=userquestion.lower()
    for i in responses:
        if i in userquestion:
            return responses[i]
    return "i am not able to get that, i am still learning."
        
#takes user input

while True:
    userinput=input("please ask your question:")
    reply= getresponseofbot(userinput)
    print("bot response:", reply)
    
    if "bye" in userinput.lower():
        break