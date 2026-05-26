import pywhatkit as pw
import pygame as pg
from PIL import Image as I
from django.core.handlers import exception

    #FUNCTION for opening logo

def open_logo():
    try:
        image= (I.open("C:\\Users\\DELL\\Pictures\\Quiz_game.jpg"))
        image.show()
    except exception as e:
        print("❌😡Logo image not found")
        print("Error:",e)



    #FUNCTION FOR MUSIC
def play_music():
    try:
        pg.init()
        pg.mixer.init()

        pg.mixer.music.load("C:\\Users\\DELL\\Downloads\\Bela Chaw Chaw.mp3")
        pg.mixer.music.play()
        time.sleep(25)

        pg.mixer.music.stop()
    except Exception as e:
        print("❌💔Music error:",e)
open_logo()
play_music()

def basic_level():
    score=0
    l = ["1.which key is used to define function in python❓","A.func","B.define","C.Def","D.function"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch =="C":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["2.which data type is immutable❓","A.List","B.set","C.tuple","D.dictionary"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch =="C":
        print("✨correct🤩answer🤍✔")
        score+=1
    else:
        print("💔wrong😡answer❌")

    l=["3.what is the output of:print(type([]))❔","A.<class list>","B.class tuple","C.class dict","D.class dictionary"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "A":
        print("✨correct🤩answer🤍✔")
        score+=1
    else:
        print("💔wrong😡answer❌")

    l=["4.which fucntion is used to display output👀❓","A.echo()","B.print()","C.display[]","D.tuple{}"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("✨correct🤩answer🤍✔")
        score+=1
    else:
        print("💔wrong😡answer❌")

    l=["5.which function converts a string to an integer👀❓","A.str()","B.bool","C.int()","D.float"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "C":
        print("✨correct🤩answer🤍✔")
        score+=1
    else:
        print("💔wrong😡answer❌")

    l=["6.which key is used for condition checking💷❓","A.bool","B.if","C.str"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("✨correct🤩answer🤍✔")
        score+=1
    else:
        print("💔wrong😡answer❌")

    l=["7.which data📝type are stores text❔","A.int","B.float","C.bool","D.str"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "D":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡"),

    l=["8.which symbol is used for comments in python👀❔","A.//","B.**","C.^*","D.#"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "D":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡"),

    l=["9.which planet🪐known as the red🔴planet❓","A.kepler","B.titan","C.mars","D.Venus"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "C":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡"),

    l=["10.what is the correct file extension for python❔👀","A.py","B.java","C.str","D.text"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "A":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡"),

    l=["11.which key is used for decision making🤔❓❔","A.loop","B.if","C.select","D.int"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")
    l=["12.which operator is used for addition👀❓","A.+","B.*","C./"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "A":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["13.which data type is used for numbers🤔❓","A.int","B.str","C.list","D.tuple"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "A":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["14.which loop is used in python🤔❔❔","A.bool","B.for","C.tuple","D.repeat"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["15.which operator is used for multiplication🤔❓","A./","B.+","C.*","D.^"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "C":
        print("😍correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")
    name = input("enter your name:")
    msg = (f"hi,{name}\n your score in quizz is:{score}")
    ph = input("enter your phone number(+91):")
    pw.sendwhatmsg_instantly(ph, msg)

    conformation = input("enter conformation wants to continue or not:")
    if conformation == "yes":
        intermidiate_level()
    else:
        print("thank you visit again")

def intermidiate_level():
    score=0
    #"🔰part-2💠intermidiate_level😎"
    print("🔰part-2💠intermidiate_level😎")
    l=["1.which of the following is an immutable data type","A.list","B.set","C.tuple","D.Dictionary"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "C":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["2.which operator is used for floor division","A./","B.//","C.%","D.**"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["3.which of the following is a python list method❔❓","A.add()","B.append()","C.insertitem"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["4.what will be the output of:print('hello'*2)👀❓","A.hellohello()","B.hello2()","C.hellohellohello"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "A":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["5.what does len() function return❔❓","A.last element","B.length of object","C.type","D.index"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["6.what will be the output of print(2**3)👀❔","A.6","B.8","C.9","D.5",],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["7.what will be the output of print(bool(0))👀❓","A.true","B.false","C.none","D.error"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["8.which loop is used when the number of iterations is known❔❓","A.while","B.for","C.do-while","D.repeat"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡"),

    l=["9.which data stucture uses key-value pairs👀❓""A.list","B.tuple","C.dictionary","D.set"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "C":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡"),

    l=["10.what will be the output pf print([1,2,3][1])👀❔❓","A.1","B.2","C.3","D.6"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎈🥳correct🎉answer🤍✨🎈")
        score+=1
    else:
        print("❌wrong💔answer😡")
    name = input("enter your name:")
    msg = (f"hi,{name}\n your score in quizz is:{score}")
    ph = input("enter your phone number(+91):")
    pw.sendwhatmsg_instantly(ph, msg)

    conformation = input("enter conformation wants to continue or not:")
    if conformation == "yes":
        hard_level()

    else:
        print("thank you visit again")


def hard_level():
    score=0
    # "🔰part-3💠hard_level😎"
    print("🔰part-3💠hard_level😎")
    l=["1.what is the type of lambda fucntion","A.method","B.class","object","D.function"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "D":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")
    l=["2.what is the output❓\nprint(bool('false'))","A.false","B.true","C.error","D.none"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")
    l=["3.what is the output❔\nx=[1,2,3]; y=x; y.append(4); print(x)","A.[1,2,3]","B.[1,2,3,4]","C.error","D.none"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["4.which of the following is mutuable","A.tuple","B.string","C.list","D.int"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "C":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["5.which keyword is used for generator","A.return","B.yield","C.error","D.none"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["6.what does init_represent👀❓","A.deconstructor","B.constructor","C.method","D.class"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["7.which of these is not a core data type❓","A.List","B.dictionary","C.tuple","D.class"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "D":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["8.what will list(range(5)) return❔❓","A.[1,2,3,4,5]","B.[0,1,2,3,4]","C.[0,1,2,3,4,5]","D.Error"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["9.which module used for random number❔","A.math","B.random","C.sys","D.os"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["10what does len([[]] return❔","A.0","B.1","C.2","D.eroor"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["11.which operator is used for identity check","A.==","B.is","C.!=","D.="],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["12.what is the output?\nprint(type(none))","A.none","B.nonetype","C.type","D.object"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["13.what is the output?\nprint('hello'[::-])","A.hello","B.olleh","C.error","D.none"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["14.what is the output of:print(type(lambda x:x))❔❓","A.lambda","B.function","C.object","D.class"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")

    l=["15.what will be output ?\nprint(0.1 + 0.2==0.3)","A.true","B.false","C.error","D.none"],
    for i in l:
        print(i)
    ch = input("Enter your input:")
    if ch == "B":
        print("🎊correct🥳answer🤍✨")
        score+=1
    else:
        print("❌wrong💔answer😡")
    name = input("enter your name:")
    msg = (f"hi,{name}\n your score in quizz is:{score}")
    ph = input("enter your phone number(+91):")
    pw.sendwhatmsg_instantly(ph, msg)

    print("Thank you,visit again!🙏")


while True:
    print("🎈welcome to 🥏quiz🎈")
    print("1.basic_level")
    print("2.intermidiate_level")
    print("3.hard_level")
    print("4.exit....💠")

    choice=input("choose option (1 or 2 or 3):")


    if choice=="1":
        print("\nbasic_level started!")
        basic_level()
        conformation=input("enter conformation wants to continue or not:")
        if conformation=="yes":
            intermidiate_level()
        else:
            print("thank you visit again")


    elif choice=="2":
        print("\nintermidiate_level started!")
        intermidiate_level()
        conformation = input("enter conformation wants to continue or not:")
        if conformation=="yes":
            hard_level()
        else:
            print("thank you visit again")


    elif choice=="3":
        print("\nhard_level started!")
        hard_level()
        print("\n🥳💎Quiz completed")
        break

    elif choice==4:
        print("thank you!🙏")
        break

    else:
        print("thank you all")
    print("Thank you so much visit again,🙏")




