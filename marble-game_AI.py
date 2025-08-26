import sys
import argparse

class Game:
    def __init__(self, gameVersion, noOfRedMarbles, noOfBlueMarbles):
        self.gameVersion = gameVersion
        self.noOfRedMarbles = noOfRedMarbles
        self.noOfBlueMarbles = noOfBlueMarbles
    
    def score_calculation(self):
        return 3 * self.noOfBlueMarbles + 2 * self.noOfRedMarbles
    
    def nextStatesCalculate(self,player):
        stateList = list()
        if self.noOfBlueMarbles >= 2:stateList.append((Game(self.gameVersion, self.noOfRedMarbles, self.noOfBlueMarbles - 2),'2_blue'))
        if self.noOfRedMarbles >= 2:stateList.append((Game(self.gameVersion, self.noOfRedMarbles - 2, self.noOfBlueMarbles),'2_red'))
        if self.noOfBlueMarbles >= 1:stateList.append((Game(self.gameVersion, self.noOfRedMarbles, self.noOfBlueMarbles - 1),'1_blue'))
        if self.noOfRedMarbles >= 1:stateList.append((Game(self.gameVersion, self.noOfRedMarbles - 1, self.noOfBlueMarbles),'1_red'))
        if self.gameVersion == 'misere':stateList = stateList[::-1]
        return stateList
    
    def terminatingCondition(self):
        return self.noOfBlueMarbles == 0 or self.noOfRedMarbles == 0
    
    def __str__(self):
        return "Red marbles:"+str(self.noOfRedMarbles)+", Blue marbles:"+str(self.noOfBlueMarbles)
    
def minMaxSearch(alphaVal, betaVal, evaluatingFunction, isMaximizingPlayer, depth, state):
    if state.terminatingCondition() or depth == 0:
        gameScore = evaluatingFunction(state)
        if state.terminatingCondition() and state.gameVersion == "misere":gameScore = -gameScore
        return gameScore, None
    
    if isMaximizingPlayer:
        nextBestMove = None
        maxEval = -sys.maxsize       # Setting max val to negative infinity to get to the maximum alpha
        for i, j in state.nextStatesCalculate("computer"):
            evaluatedScore, moveTemp = minMaxSearch(alphaVal, betaVal, evaluatingFunction, False, depth - 1, i)
            if maxEval < evaluatedScore:
                nextBestMove = j
                maxEval = evaluatedScore
            alphaVal = max(alphaVal, evaluatedScore)
            if alphaVal >= betaVal:break
        return maxEval, nextBestMove
    else:
        minEval = sys.maxsize
        nextBestMove = None
        for i, j in state.nextStatesCalculate("human"):
            evaluatedScore, moveTemp = minMaxSearch(alphaVal, betaVal, evaluatingFunction, True, depth - 1, i)
            if minEval > evaluatedScore:
                nextBestMove = j
                minEval = evaluatedScore
            betaVal = min(betaVal, evaluatedScore)
            if alphaVal >= betaVal:break
        return minEval,nextBestMove

argumentParser = argparse.ArgumentParser()
argumentParser.add_argument("noOfRedMarbles", help="Number of Red marbles", type=int)
argumentParser.add_argument("noOfBlueMarbles", help="Number of Blue marbles", type=int)
argumentParser.add_argument("gameVersion", help="Version of Game", type=str, choices=["standard","misere"], default="standard")
argumentParser.add_argument("playerOne", help="First Player", type=str, choices=["computer","human"], default="computer")
argumentParser.add_argument("depth", type=int, default=None, help="Depth for depth-limited search.")
arguments = argumentParser.parse_args()

gameObject = Game(arguments.gameVersion, arguments.noOfRedMarbles, arguments.noOfBlueMarbles)
depth = arguments.depth

evaluationFunction = lambda state: state.score_calculation()

currentPlayerTurn = arguments.playerOne
while not gameObject.terminatingCondition():
    print(gameObject)
    if currentPlayerTurn == "computer":
        i, move = minMaxSearch(-sys.maxsize, sys.maxsize, evaluationFunction, True, depth, gameObject)
        print("-> Computer chose to pick "+move[0]+" "+move[2:]+" marble")
        gameObject = next(s for s,m in gameObject.nextStatesCalculate("computer") if m == move)
        currentPlayerTurn = "human"
    else:
        if gameObject.noOfBlueMarbles >= 2 and gameObject.noOfRedMarbles >= 2:
            inpMove = input("1. Pick 2 red marbles.\n2. Pick 2 blue marbles.\n3. Pick 1 red marble.\n4. Pick 1 blue marble.\nEnter serial number of your move: ")
            if inpMove == "1":move = "2_red"
            elif inpMove == "2":move = "2_blue"
            elif inpMove == "3":move = "1_red"
            elif inpMove == "4":move = "1_blue"
        elif gameObject.noOfBlueMarbles == 1 and gameObject.noOfRedMarbles >= 2:
            inpMove = input("1. Pick 2 red marbles.\n2. Pick 1 red marble.\n3. Pick 1 blue marble.\nEnter serial number of your move: ")
            if inpMove == "1":move = "2_red"
            elif inpMove == "2":move = "1_red"
            elif inpMove == "3":move = "1_blue"
        elif gameObject.noOfBlueMarbles >= 2 and gameObject.noOfRedMarbles == 1:
            inpMove = input("1. Pick 2 blue marbles.\n2. Pick 1 red marble.\n3. Pick 1 blue marble.\nEnter serial number of your move: ")
            if inpMove == "1":move = "2_blue"
            elif inpMove == "2":move = "1_red"
            elif inpMove == "3":move = "1_blue"
        elif gameObject.noOfBlueMarbles == 1 and gameObject.noOfRedMarbles == 1:
            inpMove = input("1. Pick 1 red marble.\n2. Pick 1 blue marble.\nEnter serial number of your move: ")
            if inpMove == "1":move = "1_red"
            elif inpMove == "2":move = "1_blue"
        gameObject = next(s for s,m in gameObject.nextStatesCalculate("human") if m == move)
        currentPlayerTurn = "computer"

gameScore = gameObject.score_calculation()
if gameObject.gameVersion == "standard":
    print("Game over! "+str(currentPlayerTurn)+" Loses. Final Score:"+str(gameScore))
else:
    print("Game over! "+str(currentPlayerTurn)+" Wins. Final Score:"+str(gameScore))
