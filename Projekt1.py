import numpy as np
import matplotlib.pyplot as plt

# For a dice with x sides, the probability of each side is 1/x. And we have x sides. So 4 sides => [1/4, 1/4, 1/4, 1/4]
def pDice(sides):
    return np.full(sides, 1/sides)

#--------------------------------------------------------------------------------
# Task 1: Probability Distribution of Sum                                        
#--------------------------------------------------------------------------------

# In task 1, we use discrete convolution to find the probability distribution of the sum of the dice. Meaning, we look for the probability of each possible sum, 5-50.
# Convolution works by summing two distributions at a time. So we start with two dice, then add a third, and so on.
# Let A = U + V , B = A + X  C = B + Y. Finally S = C + Z. Where S is the sum of all possible outcomes convoluted together.
def taskOne():
    A = np.convolve(pDice(4),pDice(6) , mode = 'full')
    B = np.convolve(A ,pDice(8) , mode = 'full')
    C = np.convolve(B , pDice(12) , mode = 'full')
    S = np.convolve(C , pDice(20) , mode = 'full')
    ps = S

    return ps

def createTable(ps):
    print(f"{'Sum(S)':>5} | {'Probability':>12}")
    print("-"*30)

    for i, p in enumerate(ps, start=5):
        print(f"  {i:5d}  | {p:12.8f}")

#----------------------------------------------------------------------------------
# Task 2: Theoretical Probability of Winning                                    
#----------------------------------------------------------------------------------

# In task 2, we sum the probabilities of winning outcomes. When S <= 10 or S >= 45.
def taskTwo():
    ps = taskOne()
    pWin = ps[0:6].sum() + ps[40:46].sum() #from 5 to 10 (excl 11) and from 40 to 45 (excl 46)
    return pWin


createTable(taskOne())
print('p(win) is : ', taskTwo())

#---------------------------------------------------------------------------------
# Task 3: Simulated Probability
#----------------------------------------------------------------------------------

#number of independent trials
def taskThree(numberOfTrials):
    count = 0 # count variable counts how many times we find S <= 10  or S >= 45

    # generete random numbers for each dice and sum them up
    for i in range(numberOfTrials):
        U = np.random.randint(1,5)
        W = np.random.randint(1,7)
        X = np.random.randint(1,9)
        Y = np.random.randint(1,13)
        Z = np.random.randint(1,21)

        newS = U + W + X + Y + Z # add the sum of the dice 

        # If winning outcome, add to value.
        if newS <= 10 or newS >=45:
            count += 1

    return count / numberOfTrials 

print('p(win1000) is',taskThree(1000))
    
#-------------------------------------------------------------------------------
# Task 4: Experimental Probability vs Theoretical Probability
#-------------------------------------------------------------------------------

# generates xpoints in powers of b, starting from a given exponent 'start'. b^(start, start+1, ..., start+n-1)
def xpointsGenerator(bas, startExp, endExp):
    length = endExp - startExp + 1
    array = np.full(length, 0)
    for i, exp in enumerate(range(startExp, endExp + 1)):
        array[i] = bas ** exp
    return array

xpoints = xpointsGenerator(10,3,8)
ypoints = np.full(len(xpoints), 0.0)

# Apply task3 on each xpoint from array above.
for i in range(len(xpoints)):
    ypoints[i] = taskThree(xpoints[i])

theoreticalProbability = taskTwo()

# Reference: https://www.youtube.com/watch?v=as3QfqHOHc8 - For most of plotting and stuff
# Plotting the results
plt.plot(xpoints, ypoints, label='Experimental Probability')
plt.axhline(y=theoreticalProbability, color='r', label='Theoretical Probability')
plt.text(xpoints[0], theoreticalProbability, f'{theoreticalProbability:.6f}', color='red', va='bottom', ha='left')
plt.yscale('log')
plt.xscale('log')
plt.legend()
plt.show()

# Written in this form in order to easily put it into Latex
for i in range(len(xpoints)):
    print('(' + str(xpoints[i]) + ', ' + str(ypoints[i])+ ')')

#---------------------------------------------------------------------------------
# Task 5: Precentual Error
#---------------------------------------------------------------------------------

print('Theoretical probability of winning: ' + str(theoreticalProbability))

def createTable2():
    print(f"{'Tries':>14} | {'ExperimentalProbability':>24} | {'PrecentualError':>6}")
    print("-"*50)

    for x, y in zip(xpoints, ypoints):
        procentualError = abs(1 - (y / theoreticalProbability)) * 100
        print(f"  {x:14d}  | {y:24.8f} | {procentualError:6.4f}%")

createTable2() # In task5, we use the ypoints from task 4 and add the precentual error.

# By analyzing the table, we can see when the precentual error goes over 10% for task 5. Generally above 10000 trials, the error is below 10%.