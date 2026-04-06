import cv2
from cvzone.HandTrackingModule import HandDetector



class Button:
    def __init__(self,pos,width,height,value):

        self.pos=pos
        self.width=width
        self.height=height
        self.value=value

    def draw(self,img):

        cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),(225,225,225),cv2.FILLED)

        cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),(50,50,50),2)

        cv2.putText(img,self.value,(self.pos[0]+40,self.pos[1]+75),cv2.FONT_HERSHEY_PLAIN,2,(50,50,50),3)

    def checkClick(self,x,y):

        if self.pos[0]<x< self.pos[0]+self.width and \
            self.pos[1]<y< self.pos[1]+self.height:


            return True
        
        return False
                    

                    # cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),(255,255,255),cv2.FILLED)

                    # cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),(50,50,50),2)

                    # cv2.putText(img,self.value,(self.pos[0]+30,self.pos[1]+50),cv2.FONT_HERSHEY_PLAIN,2,(0,0,0),5)


# web cam

cap=cv2.VideoCapture(0)

cap.set(3,1280)       #    width 

cap.set(4,720)        #    height

detoctor=HandDetector(detectionCon=.8,maxHands=1)

# creating button
buttonListValue=[['7','8','9','*'],
                 ['4','5','6','-'],
                 ['1','2','3','+'],
                 ['0','/','.','=']]

buttonList=[]

for x in range(4):
    for y in range(4):
        xpos=x*130+400
        ypos=y*130+200
        buttonList.append(Button((xpos,ypos),120,120,buttonListValue[y][x]))

#button1=Button((400,150),100,100,"5")


myeqn=""
delayCounter = 0
while True:

    # get image
    success,img=cap.read()
    img = cv2.resize(img, (1280, 720))
    img= cv2.flip(img,1)


    # detection of hand
    hands,img=detoctor.findHands(img,flipType=False)

    # draw all
    #button1.draw(img)

    cv2.rectangle(img,(400,80),(400+520,80+100),(225,225,225),cv2.FILLED)
    cv2.rectangle(img,(400,80),(400+520,80+100),(50,50,50),2)

    for  button in buttonList:
        button.draw(img)

        #check the hand
    if hands:
        try:
            lmlist = hands[0]['lmList']

            if len(lmlist) >= 13:
                x1, y1 = lmlist[8][0], lmlist[8][1]
                x2, y2 = lmlist[12][0], lmlist[12][1]

                # calculate distance manually
                length = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5

                #print(length)

                if length < 50 and delayCounter==0:
                    for button in buttonList:

                        if button.checkClick(x1, y1):

                           

                            value=button.value

                            # highlight button
                            cv2.rectangle(img, button.pos,
                                        (button.pos[0]+button.width, button.pos[1]+button.height),
                                        (0,255,0), cv2.FILLED)

                            cv2.putText(img, button.value,
                                        (button.pos[0]+40, button.pos[1]+75),
                                        cv2.FONT_HERSHEY_PLAIN, 2, (0,0,0), 3)
                            if value == "=":
                                try:
                                    myeqn = str(eval(myeqn))
                                except:
                                    myeqn = "Error"

                            elif value == "C":
                                myeqn = ""

                            else:
                                myeqn += value

                            delayCounter=1

                            print("Pressed:", value)

                            # import time
                            # time.sleep(0.2)

                            print("Pressed:", button.value)

        except Exception as e:
            print("Error:", e)


    # Avoid Duplicate
    
    if delayCounter != 0:

        delayCounter+=1

        if delayCounter >10 :
            delayCounter=0



    
    # display the equation

    cv2.putText(img,myeqn,(305,80),cv2.FONT_HERSHEY_PLAIN,2,(255,0,0),3)


    # cv2.rectangle(img,(100,100),(200,200),(225,225,225),cv2.FILLED)
    # cv2.rectangle(img,(100,100),(200,200),(50,50,50),3)
    # cv2.putText(img,"9",(100+20,100+50),cv2.FONT_HERSHEY_PLAIN,2,(50,50,50),3)

    cv2.imshow('image',img)

    # cv2.waitKey(1)
    if cv2.waitKey(1) & 0xFF ==ord("q"):
        break


