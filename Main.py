import colorama
from colorama import Fore, Style
from textblob import TextBlob
#Initializing colorama for colored output
colorama.init()
print(f"{Fore.CYAN} Welcome to Sentiment Spy! {Style.RESET_ALL}")
username= input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip()
if not username:
    username="Mystery User" #(Fallback if user doesnt entr a name)
conversation_history=[] #store conversation as a list of tuples: (text,polarity,sentiment_type)
print(f"\n{Fore.CYAN}Hello, User{username}!")
print(f"Type a Sentence and I will analyze your sentences with TextBlob and show you the sentiment. ")
print(f"Type {Fore.YELLOW}reset{Fore.CYAN}, {Fore.YELLOW}reset{Fore.CYAN}," f"or {Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")
while True:
    userinput= input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip()

    if not userinput:
        print(f"{Fore.RED}Please enter some text or a walid command.{Style.RESET_ALL}")
        continue
    #check for commands
    if userinput.lower() == "exit":
        print(f"\n{Fore.BLUE} Exiting Sentiment Spy. Farewell, Agent{username}! {Style.RESET_ALL}")
        break
    elif userinput.lower() == "reset":
        conversation_history.clear()
        print(f"{Fore.CYAN} All conversation history cleared!{Style.RESET_ALL}")
        continue
    elif userinput.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No convdrsation history yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}Conversation Hiatory:{Style.RESET_ALL}")
            for idx, (text, polarit, sentiment_type) in enumerate(conversation_history, start=1):
                #choose color & emoji based on sentiment
                if sentiment_type == "Positive":
                    color= Fore.HREEN 
                    emoji= "#"
                elif sentiment_type=="Negative":
                    color = Fore.RED
                    emoji= "#"
                else:
                    color= Fore.YELLOW
                    emoji= "#"
                print(f"{idx}, {color}{emoji} {text}" f"Polarity: {polarity:.2f}, {sentiment_type} {Style.RESET_ALL}") 
        continue
    #analyze sentiment
    polarity=TextBlob(userinput).sentiment.polarity
    if polarity > 0.25:
        sentiment_type="Positive"
        color= Fore.GREEN
        emoji="#"
    elif polarity<-0.25:
        sentiment_type= "Negative"
        color= Fore.RED
        emoji="#"
    else:
        sentiment_type="Neutral"
        color= Fore.YELLOW
        emoji="#"
    #store in History
    conversation_history.append((userinput, polarity, sentiment_type))
    #Print result with color, emjois, and polarity
    print(f"{color}{emoji} {sentiment_type} sentiment detected!" f"Polarity:{polarity:.2f}")