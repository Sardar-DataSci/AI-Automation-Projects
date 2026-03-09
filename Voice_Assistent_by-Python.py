import pyttsx3

import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
time=datetime.datetime.now()
import os
print(time)
#------------------Function-------------------------
def sptext():
    recognizer= sr.Recognizer()
    with sr.Microphone() as source:
        print("                Listening Voice....")
        recognizer.adjust_for_ambient_noise(source)   
        audio=recognizer.listen(source)
        try:
            print("           Recognizing the voice and printing the vocie")
            data=recognizer.recognize_google(audio)
            print(data)
            return data
        except sr.UnknownValueError():
            print("Not Understanding")
  

def txtspeech(user):
    
        try:
            engine=pyttsx3.init()
            voices=engine.getProperty("voices")
            engine.setProperty("voice",voices[1].id)
            rate=engine.getProperty("rate")
            engine.setProperty("rate",100)
            engine.say(user)
            engine.runAndWait()
        except Exception as e:
            print(e)    
# print()
# print()
# print("---------------------------Speech To Text Converter---------------------")
# print()
# sptext()
# print("---------------------------Text To Speech Converter---------------------")
# while True:        
#     user=("What is your name")
#     txtspeech(user)   
#     user1=input("Do you want to convert more text into speech(yes/no):").lower().strip() 
#     if user1=="no":
#          print("Thank You..")
#          break
    

    
    
while True: 
        # if sptext().lower() == "hey peter": 
            data1=sptext()
            if data1 == "what is your name":
                name="My Name is python" 
                txtspeech(name)
            elif data1 =="where are you from":
                name="I am from coding language"
                txtspeech(name)
            elif data1=="what is your job":
                name="I help to build chatbots and artifcial intellegince"
                txtspeech(name) 
            elif data1=="what is time now":
                time=datetime.datetime.now().strftime("%I%M%P")
                txtspeech(time)
            elif data1=="open YouTube":
                webbrowser.open("https://www.youtube.com/") 
            elif data1=="Netflix":
                 webbrowser.open("https://www.netflix.com/browse") 
            elif data1=="smile":
                 joke1=pyjokes.get_joke(language="urdu",category="neutral")    
                 txtspeech(joke1)
                 print(joke1)
            elif data1=="play song":
                 add="/Users/jawadjahangir/Documents/Humza ds/Important Guidelines" 
                 listsong=os.listdir(add)
                 print(listsong)
                 os.path.join(add,listsong[1])  
            elif data1=="exit":
                 txtspeech("Thank You")
                 break            
            else:
                 print("Invalid Instruction") 

        # else:
        #      print("Thank You")