
#precipitation
rf = {'January': '133.5', 'February': '64.3', 'March': '104.4', 'April': '86.3', 
            'May': '48.5', 'June': '35.4', 'July': '55.3', 'August': '84.9', 
            'September': '104.5', 'October': '104.4', 'November': '122.6', 'December': '119.5'}



def maximum(rf):            #maximum value function
    max_rf = None           #initialize variable
    max_val = float(0)      #initialize variable with 0
    for key, val in rf.items():     #loop through each key-value pair in dict
        if float(val) > max_val:    #if new value is greater than previous max, assign that val to max
            max_val = float(val)
            max_rf = key

    if max_val < 0:
        print('Error: negative precipitation values not allowed')
        exit()
    else:
        return max_rf, max_val

def minimum(rf):        #minimum value function
    min_rf = None           #initialize variable       
    min_val = float('inf')  #initialize variable with infinity
    for key, val in rf.items():     #loop through each key-value pair in dict
        if float(val) < min_val:    #if new value is less than previous min, assign that val to min
            min_val = float(val)
            min_rf = key
    return min_rf, min_val

def average(rf):        #average value function
    total_rf = sum(float(value) for value in rf.values())
    average_rf = total_rf / len(rf)
    return average_rf

def exceedingMean(rf, average_rf):  #function to find the average value
    count = 0                       #loop count
    for item in rf:                 #iterate through each item
        if float(rf[item]) > average_rf:    #if greater than average, incremenet count
            count += 1
    return count

#bubble sort function
def descBubbleSort(rf):

    items = list(rf.items())        #initialize variables, create list of precipitation values
    temp = 0
    n = len(items)
    

    for i in range(n):  #go through values
        for j in range(0, n-i-1):   #go through each value for each i loop (n^2 efficiency)
            if float(items[j][1])  < float(items[j + 1][1]):    #if new item is greater
                temp = items[j]     #swap values
                items[j] = items[j + 1]
                items[j + 1] = temp
    sorted_rf = dict(items)         #turn list back into dictionary
    return sorted_rf

#convert all inches to cm
for key in rf:
    cm_val = float(rf[key]) * 2.54
    rf[key] = str(cm_val)





#BEGINNING OF MAIN PROGRAM




#call each function, main program
sorted_rf = descBubbleSort(rf)
max_rf, max_val = maximum(rf)
min_rf, min_val = minimum(rf)
average_val = average(rf)
exceeds_mean = exceedingMean(rf, average_val)

#print results with formatting
print('Precipitation data in cm: ', end="")
print(rf)
print()
print('Month with maximum precipitation: ' + max_rf + ', '+ str(max_val) + ' cm')
print('Month with minimum precipitation: ' + min_rf + ', '+ str(min_val) + ' cm')
print('Average precipitation: ' + str(average_val)+ ' cm')
print('Number of months that exceeded mean precipitation: ' + str(exceeds_mean))
print('Sorted months (descending order): ', end="")
#only print month names
for key in sorted_rf.keys():
    print(key + ', ', end ="")
print()




