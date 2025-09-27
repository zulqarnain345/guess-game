import random

class game:
    def __init__(self):
        self.count=0
        self.countwin=0
        self.countloss=0
        print(f"{"-"*6}welcome to the guess game{"-"*6}")
        self.name=input("enter the name:: ")
        self.num1=input("enter the number between you want to play game or press the q to exict the game:: ")
        if(self.num1.isdigit()):
            self.num1=int(self.num1)
        else:
            self.press()
        
    
    def press(self):
        if(self.num1=="q" or self.num1=="Q"):
            self.userdata()
            exit()
    

    def data(self):
        with open("file.txt","a") as f:

            f.write(f"Name:: {self.name} \n")
            f.write(f"you win {self.countwin},times \n")
            f.write(f"you win {self.countwin},times \n")
            f.write("\n")

    def userdata(self):

        print("GAME OVER")
        print(f"you loss {self.countloss},times")
        print(f"you win {self.countwin},times")
        print("you reach your attept")      



    def comparizon(self):
        if(self.count==5):
            self.userdata()
            return
        else:  
            if(self.num2==self.num3):
                print("YOU WON the game")
                self.count=self.count+1
                self.countwin=self.countwin+1
                self.number()
            else:
                print("better luck next time")    
                self.count=self.count+1
                self.countloss=self.countloss+1
                self.number()


    def number(self):
        while True:
            self.num3=input(f"enter the number between the 1 to {self.num1} or prees the q to exict the game:: ")
            if(self.num3.isdigit()):
                self.num3=int(self.num3)
            else:
                self.press()
            
            if(self.num3< 1 or self.num3>self.num1):
                print("YOU enter wrong no")
            else:    
                self.num2=random.randint(1,self.num1)
                break
        print(f"the guess number is:: {self.num2}")
        self.comparizon()

        

    
    


g=game()
g.number()
g.data()
