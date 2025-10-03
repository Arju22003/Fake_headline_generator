'''
1, what build 
   fake +funny
   list of word

2 how?
   3-4 words
   subjects=who ,what
   actions riding,dances,eat etc
   places(objects where)

3 concepts
    lists
    random.choice()
    print()
    input()
    while loop   for user user wants stop then stop
    string concatenation or f-strings

4. h.w. 
  add sports,politics
  user-> personal
         person
         place 
          
         user se info leker fake massege banana

   save karna chaheh to save

*** Pshedu code
   1.srat
   2.random module import
   3.create indian subjects
   4. create list of india actions
   5. create a list of indian place or things
   6. start a loop that keeps running untill the user says"no"
       1. randomly choose item from each list(subject,action,place)
       2.combine three choosen words into one sentence using string formating
       3.print final fake headlines
       4. ask the user if they wants to generates another headline 
       5. if user say no end the loop

   7. print good bye
   8. end the program

'''

# 1.import the random module

import random

# 2. Create subjects

subjects=["Shahrukh khan","Virat kohli","Nirmala sitaraman","A mumbai cat","A group of monkeys","Prime Minister Modi","Auto rickshaw"]

actions=["launches","cancels","dances with","eats","declares war on","orders","celebrates"]

places_or_things=["at red fort", "mumbai local train","plate of samosa","ganaga ghat","during IPL matches","india gate"]

# 3. start the headline generator
while(True):
    sub=random.choice(subjects)
    action=random.choice(actions)
    place=random.choice(places_or_things)

    headline=f"BREAKING NEWS : {sub} {action} {place} ."
    print("\n" + headline)

    user_input=input("Do you want another headline ? (yes/no) :").strip().lower()   # yes or no ke aage pichhe koi extra space ho to usko remove kar dega
    if user_input=="no":
        break

# print goodbye message
print("Thanks for using this Fake News Generator. Have a fun day ")


