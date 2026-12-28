#Q1.1
def build_list(n): #function defined
    number=0 #to help me ensure that the user enters n integers
    digit=0 #to store the user's numbers
    original_list=[] #list that the user's integers must go into
    while number<n:
        digit=int(input("Enter a number:"))
        original_list.append(digit) #add each integer to the list
        number+=1 #increment by 1 until it reaches n
    return original_list #must return the list with all the integers
user_n=int(input("Enter any integer n :")) #ask the user to give n a value

list_built=build_list(user_n) #since the function created the list, i want the
                                # list it built to be in the main so that i can use it for other functions
print("List built from user input: ")
print(list_built)
#Q1.2
def count_evens_odds(original_list): #second function which must take the list built previously
    counter_even=0 #these 2 counters help me keep track of the amount of even and odd numbers
    counter_odd=0
    for i in range(len(original_list)): #this loop is helping me traverse the list built previously
        if original_list[i]%2==0:
            counter_even+=1
        else:
            counter_odd+=1
    return counter_odd, counter_even #must return the total amount of even and odd numbers individually
counter_odd,counter_even=count_evens_odds(list_built) #i want the counter_odd and counter_even to also be defined in the main
print("even numbers in the list:")
print(counter_even)
print("odd numbers in the list:")
print(counter_odd)

#Q1.3
def remove_all(Numbers,value):
    no_repeats=[] #new list for non-occurring digits
    for i in range(len(Numbers)):
        if Numbers[i]!=value:
         no_repeats.append(Numbers[i])   
    return no_repeats
user_input=int(input("Enter a value that is reoccurring in the list :"))
unique_numbers=remove_all(list_built,user_input)
print("List containing all non-recurring numbers:")
print(unique_numbers)

#Q1.4
def largest(numbers):
    if numbers==[]:
        return None
    else:
        current_max=numbers[0]
        for i in range(len(numbers)):
            if numbers[i]>current_max:
                current_max=numbers[i] #new max
    return current_max
biggest=largest(list_built)
print("The largest digit in the list:")
print(biggest)

#Q1.5
def average(numbers):
    total=0
    if numbers==[]:
        return 0
    else:
        for i in range(len(numbers)):
                total+=numbers[i]
        avg=total/len(numbers)
    return avg
real_avg=average(list_built)
print("The average of the numbers in the list:")
print(real_avg)

#Q1.6
def reverse_list(Numbers):
    reversed_list=[] #list that is going to store the values in reverse order
    for i in range(len(Numbers)-1,-1,-1):#start from the last index and decrement by 1 each time
        reversed_list.append(Numbers[i])
    return reversed_list
reverse_order=reverse_list(list_built)
print("The numbers in the list in reverse order:")
print(reverse_order)


#Q1.7
def unique_values(numbers):
    new_list=[] #this list will contain all the new unique values
    for i in range(len(numbers)):
        if numbers[i] not in new_list:#condition to check whether a number already appears in the new list
                                        # and if not, it should  be appended to that list
            new_list.append(numbers[i])
        
    return new_list
unique_list=unique_values(list_built)
print("List containing unique values:")
print(unique_list)
    

