import random                           #importing the random function
random.seed(12210325)                   #seed used for randomness
rand_array = []                         #initialize random array

for i in range(0,10):                   #iterate through 10 times
    rand_int = random.randint(0, 100)    #pick a random number between 0 and 100, inclusive
    rand_array.append(rand_int)         #append new random number to array



def mergeSort(array):                   #mergeSort function
    if len(array) <= 1:                 #only sort if array size greater than 1
        return array
    
    middle = len(array) //2             #devide array down the middle
    left_array = array[:middle]         #assign left side to left_array
    right_array = array[middle:]        #assign right side to right_array

    mergeSort(left_array)               #recursively call mergeSort on each new arrayw
    mergeSort(right_array)

    i = 0                               #initialize all 3 loop variables
    j = 0
    k = 0

    while i < len(left_array) and j < len(right_array) :    #go through each element in the arrays
        if left_array[i] < right_array[j]:                  #if left value is less than right
            array[k] = left_array[i]                        #move left value into position
            i +=1                                           #increment appropriate loop variable
            k +=1
        else:                                               #otherwise, if right value is less than right
            array[k] = right_array[j]                       #move right value into position
            j +=1                                           #increment appropriate loop variable
            k +=1

    while i < len(left_array):                              #new loop, while i is less than the length of left array
        array[k] = left_array[i]                            #assign each value of left_array to array, increment
        i +=1
        k +=1
    
    while j < len(right_array):
        array[k] = right_array[j]                          #assign each value of right_array to array, increment
        j +=1
        k +=1

    return



print('Unsorted random array: ', end="")                    #print unsorted and sorted array with formatting
print(rand_array)
print()
mergeSort(rand_array)
print('Sorted random array: ', end="")
print(rand_array)
print()


