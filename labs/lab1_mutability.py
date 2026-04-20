# ===== Part 1 — Explore Mutability =====

#===== Task 1: Before running this code, write your prediction as a comment===== 

a = [1, 2, 3]
b = a
b.append(4)
print(a) # YOUR PREDICTION: # a will be [1, 2, 3, 4] due to shallow copy
x = (1, 2, 3)
y = x
#y.append(4)
# y is a tuple and thats why its immutable. so, we cannot append to y.

#===== Task 2: Label each as MUTABLE or IMMUTABLE in a comment. Briefly explain your answer ===== 

item1 = 'hello' #IMMUTABLE, Strings cannot be changed after creation. operations like item1 += '!' 
                #actually creates a new string object rather than changing the original.
item2 = [1, 2, 3] # MUTABLE, Lists can be changed in place. 
item3 = {'key': 'value'} # MUTABLE. item3 is a dictionary and dictionaries are mutable. 
item4 = (10, 20) # IMMUTABLE, item4 is a tuple and tuples cannot be changed after creation.
item5 = {1, 2, 3} # MUTABLE, item5 is set and sets are mutable.
item6 = 42 # IMMUTABLE, integers are immutable. Any operation like item6 += 1 creates a new integer object.


# ===== Part 2 — Bug Hunt: Unexpected Mutation =====

def remove_inactive_users(user_list):
 user_list.remove('inactive_user')
 return user_list
users = ['alice', 'bob', 'inactive_user', 'carol']
active_users = remove_inactive_users(users)
print('Active users:', active_users)
print('Original list:', users) # This should not be modified but it is modified by the function.

# ===== MY FIX: ===== 
def remove_inactive_users(user_list):
 new_list=user_list.copy()
 new_list.remove('inactive_user')
 return new_list
users = ['alice', 'bob', 'inactive_user', 'carol']
active_users = remove_inactive_users(users)
print('Active users:', active_users)
print('Original list:', users) 


# ===== Part 3 — The GIL in Practice =====

import threading, time
counter = 0
def increment():
 global counter
 for _ in range(1_000_000):
  counter += 1
start = time.time()
threads = [threading.Thread(target=increment) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print(f'Counter: {counter}, Time: {time.time() - start:.2f}s')
# YOUR GIL EXPLANATION: # The Global Interpreter Lock (GIL) in Python ensures that only one 
# thread executes Python code at a time, even on multi-core CPUs.
# In this CPU-bound loop, threads cannot run in parallel on multiple cores.
# Instead, they take turns, causing context-switching overhead.
# Therefore, adding more threads does not speed up execution.