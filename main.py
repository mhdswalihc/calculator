import cv2
from cvzone.HandTrackingModule import HandDetector

# ---------------- BUTTON CLASS ---------------- #
class Button:
    def __init__(self, pos, width, height, value):
        self.pos = pos
        self.width = width
        self.height = height
        self.value = value

    def draw(self, img):
        x, y = self.pos

        # button
        cv2.rectangle(img, self.pos, (x+self.width, y+self.height),
                      (225,225,225), cv2.FILLED)
        cv2.rectangle(img, self.pos, (x+self.width, y+self.height),
                      (50,50,50), 2)

        # centered text
        cv2.putText(img, self.value, (x+35, y+75),
                    cv2.FONT_HERSHEY_PLAIN, 3, (50,50,50), 3)

    def checkClick(self, x, y):
        if self.pos[0] < x < self.pos[0]+self.width and \
           self.pos[1] < y < self.pos[1]+self.height:
            return True
        return False


# ---------------- CAMERA ---------------- #
cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)

# ---------------- CALCULATOR LAYOUT ---------------- #
buttonListValue = [
    ['7','8','9','*'],
    ['4','5','6','-'],
    ['1','2','3','+'],
    ['C','0','=','/']   # added C
]

buttonList = []

# RIGHT SIDE POSITIONING
startX = 800   # 👉 move right
startY = 200
size = 100
gap = 20

for y in range(4):
    for x in range(4):
        xpos = startX + x*(size+gap)
        ypos = startY + y*(size+gap)
        buttonList.append(Button((xpos, ypos), size, size, buttonListValue[y][x]))

# ---------------- VARIABLES ---------------- #
myeqn = ""
delayCounter = 0

# ---------------- MAIN LOOP ---------------- #
while True:
    success, img = cap.read()
    img = cv2.resize(img, (1280, 720))
    img = cv2.flip(img, 1)

    # detect hand
    hands, img = detector.findHands(img, flipType=False)

    # ---------------- DISPLAY BOX ---------------- #
    cv2.rectangle(img, (startX, startY-100),
                  (startX + 4*(size+gap), startY-20),
                  (225,225,225), cv2.FILLED)
    cv2.rectangle(img, (startX, startY-100),
                  (startX + 4*(size+gap), startY-20),
                  (50,50,50), 2)

    # equation text
    cv2.putText(img, myeqn[-10:], (startX+10, startY-40),
                cv2.FONT_HERSHEY_PLAIN, 3, (255,0,0), 3)

    # draw buttons
    for button in buttonList:
        button.draw(img)

    # ---------------- HAND INTERACTION ---------------- #
    if hands:
        try:
            lmlist = hands[0]['lmList']

            if len(lmlist) >= 13:
                x1, y1 = lmlist[8][0], lmlist[8][1]
                x2, y2 = lmlist[12][0], lmlist[12][1]

                # distance
                length = ((x2-x1)**2 + (y2-y1)**2)**0.5

                #print(length)

                if length < 40 and delayCounter == 0:

                    for button in buttonList:
                        if button.checkClick(x1, y1):

                            value = button.value

                            # highlight
                            cv2.rectangle(img, button.pos,
                                          (button.pos[0]+button.width,
                                           button.pos[1]+button.height),
                                          (0,255,0), cv2.FILLED)

                            cv2.putText(img, value,
                                        (button.pos[0]+35, button.pos[1]+75),
                                        cv2.FONT_HERSHEY_PLAIN, 3, (0,0,0), 3)

                            # -------- LOGIC -------- #
                            if value == "=":
                                try:
                                    myeqn = str(eval(myeqn))
                                except:
                                    myeqn = "Error"

                            elif value == "C":
                                myeqn = ""

                            else:
                                # avoid double operators
                                operators = ['+','-','*','/']
                                if len(myeqn) > 0:
                                    if value in operators and myeqn[-1] in operators:
                                        pass
                                    else:
                                        myeqn += value
                                else:
                                    if value not in operators:
                                        myeqn += value

                            delayCounter = 1
                            print("Pressed:", value)

        except Exception as e:
            print("Error:", e)

    # ---------------- DEBOUNCE ---------------- #
    if delayCounter != 0:
        delayCounter += 1
        if delayCounter > 10:
            delayCounter = 0

    cv2.imshow("image", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


