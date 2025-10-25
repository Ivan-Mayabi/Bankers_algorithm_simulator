import pandas as pd
import csv

safe = False
no_resources = 0
no_processes = 0
unsafe = False

"""----------------DYNAMICALLY FILL IN THE FILES--------------------"""
# # Open the allocated file and write the columns for resources
# with open('allocated.csv','w',newline='') as file:
#     no_resources = int(input('\nHow many resources do you have? \nAssumed: Greater than 1, Less than 5 for faster demonstration \n'))
#     resources = ['Process']
#     count = 1

#     no_resources_local = no_resources
#     # Add on some resources
#     while no_resources_local != 0:
#         # Give the column heads names
#         resources.append('R'+str(count))
#         no_resources_local -= 1
#         count +=1

#     no_resources_local = count-1
#     # Commit to the file
#     writer = csv.writer(file)
#     writer.writerow(resources)

# # Open the requested file and write the columns for resources
# with open('requested.csv','w',newline='') as file:
#     resources = ['Process']
#     count = 1

#     no_resources_local = no_resources
#     # Add on some resources
#     while no_resources_local != 0:
#         # Give the column heads names
#         resources.append('R'+str(count))
#         no_resources_local -= 1
#         count +=1

#     no_resources_local = count-1
#     # Commit to the file
#     writer = csv.writer(file)
#     writer.writerow(resources)

# # Open the remaining file and write the columns for resources
# with open('remaining.csv','w',newline='') as file:
#     resources = []
#     count = 1

#     no_resources_local = no_resources
#     # Add on some resources
#     while no_resources_local != 0:
#         # Give the column heads names
#         resources.append('R'+str(count))
#         no_resources_local -= 1
#         count +=1

#     no_resources_local = count-1
#     # Commit to the file
#     writer = csv.writer(file)
#     writer.writerow(resources)

# # Specify the processes that you have, specifically the allocated
# with open('allocated.csv','a',newline='') as file:
#     # Get the number of processes that are there
#     no_processes = int(input('\nHow many processes do you have? \nAssumed: Greater than 1, Less than 5 for faster demonstration \n'))
#     no_processes_local = no_processes
    
#     # Get the writer
#     writer=csv.writer(file)

#     # Allow forward counting of processes
#     count_processes=1

#     print("\n\t\t\t\t\tFILL IN THE ALLOCATED MATRIX")
#     while no_processes_local>0:
#         # Allow foward counting of resources
#         count_resources = 1
#         process = [count_processes]

#         no_resources_local = no_resources

#         print("\n")
#         while no_resources_local>0:
#             # Get the number of allocated resources
#             try:
#                 allocated = int(input("How many instances of R"+str(count_resources) +" are allocated to P"+str(count_processes) +"\n"))
#                 process.append(allocated)
#                 count_resources+=1
#                 no_resources_local-=1
#             except ValueError:
#                 print("Please enter numbers only")
            
#         # Write to the file
#         writer.writerow(process)
#         no_processes_local-=1
#         # Increment processes
#         count_processes+=1

# # Specify the number of requested processes
# with open('requested.csv','a',newline='') as file:
#     # Get the number of processes that are there
#     no_processes_local = no_processes
    
#     # Get the writer
#     writer=csv.writer(file)

#     # Allow forward counting of processes
#     count_processes=1

#     print("\n\t\t\t\t\tFILL IN THE REQUESTED MATRIX")
#     while no_processes_local>0:
#         # Allow foward counting of resources
#         count_resources = 1
#         process = [count_processes]

#         no_resources_local = no_resources

#         print("\n")
#         while no_resources_local>0:
#             # Get the number of allocated resources
#             try:
#                 allocated = int(input("How many instances of R"+str(count_resources) +" are requested by P"+str(count_processes) +"\n"))
#                 process.append(allocated)
#                 count_resources+=1
#                 no_resources_local-=1
#             except ValueError:
#                 print("Please enter numbers only")
            
#         # Write to the file
#         writer.writerow(process)
#         no_processes_local-=1
#         # Increment processes
#         count_processes+=1

# # Specify the remaining number of resources that you have
# with open('remaining.csv','a',newline='') as file:
#     # Get the number of resources that are there
#     no_resources_local = no_resources
    
#     # Get the writer
#     writer=csv.writer(file)

#     # Allow foward counting of resources
#     count_resources = 1

#     process = []

#     print("\n\t\t\t\t\tFILL IN THE REMAINING MATRIX")
#     while no_resources_local>0:
#         print("\n")
#         # Get the number of remaining resources
#         try:
#             remained = int(input("How many instances of R"+str(count_resources) +" are remaining\n"))
#             process.append(remained)
#             count_resources+=1
#             no_resources_local-=1
#         except ValueError:
#             print("Please enter numbers only")
            
#     # Write to the file
#     writer.writerow(process)


# Read the allocated and requested
allocated = pd.read_csv('allocated.csv')
requested = pd.read_csv('requested.csv')
remaining  = pd.read_csv('remaining.csv')
original_process = allocated['Process']

# Get the max 
max = allocated + requested
max['Process']=allocated['Process']

# Get the need matrix
need = max - allocated
need['Process']=allocated['Process']

"""-----------------Open the file----------------------"""
print("\nAllocated")
print(allocated)
print("\nRequested")
print(requested)
print("\nRemaining")
print(remaining)
print("\nMax")
print(max)
print("\nNeed")
print(need)

"""-------------------Banker's Algorithm--------------------"""
# Initialise the available matrix and the order matrix
available = remaining
order = []

def bankers():
    global available
    global order
    global need
    global remaining
    global allocated
    global unsafe


    # Get the next items to be calculated
    next_mask = (need['sum']==0)
    next = need[next_mask]
    # print(next)

    if len(next)>0:
        # Get the process at the top of the next
        next.reset_index(drop=True, inplace=True)
        top_process = next.loc[0,'Process']
        # print(top_process)

        # Add the top_process to the order
        order.append('P'+str(int(top_process)))

        # Go to the allocated of the top process and get the values
        mask = (allocated['Process']==top_process)
        processing = allocated[mask]
        # print(processing)

        # Add those values to the available matrix
        adding = processing.drop(columns=['Process'])
        adding.reset_index(drop=True,inplace=True)

        # Can only add individual rows using this method
        new_available= adding.loc[0]+available.loc[0]
        available.loc[0] = new_available
        
        # Update the need and allocated matrix
        need_index_mask = (need['Process']==top_process)
        need_index=need[need_index_mask].index[0]
        # print(need_index)

        allocated_index_mask= (allocated['Process']==top_process)
        allocated_index=allocated[allocated_index_mask].index[0]
        # print(allocated_index)

        allocated.drop(index=allocated_index,inplace=True)
        need.drop(index=need_index,inplace=True)

        print("\nAvailable\n")
        print(available)

        # Allocate the new resource to the need table based off of if it will make it zero
        """* This is to create the new need matrix
        - Get the value of the available
        - Get what the thing needed prior
        - If subtracting the two rows makes the values of every single column on that row <=0
        - Then make its  sum to be equal to zero"""

        # print(need)
        next_index = 'None'
        if len(need)>0:
            for index,needed in need.drop(columns=['Process','processed','sum']).iterrows():  
                values = needed.to_frame().T-available.loc[0]
                values_mask = values<=0
                # print(values_mask)
                if values_mask.all().all():
                    next_index=index
                    # Get the next thing to be manipulated
                    need.loc[index,'sum']=0
                else:
                    continue
        
            # print(need)
    else:
        unsafe = True
        print("You have transitioned into an unsafe state, we cannot continue")
    

"""----------------Safe Algorithm-----------------------"""
# Initialise the sum column in the need data frame
need['sum']=0
need['processed']='False'

# Get if the need matrix is safe or unsafe
need['sum']=need.drop(columns=['Process','processed']).sum(axis=1)
safe=(need['sum']==0).any()

# Print the new need Matrix
print("\nNeed + sum shown")
print(need)

if safe:
    while len(need)>0 and unsafe==False:
        bankers()
else:
    print("The system is in an unsafe state")

if len(order)>0:
    print("\n------Order-------\n")
    print(order)

"""* QN. Does this not assume that we are not going to go beyond the system resources?
- For example, if the system -> was safe-> and had a process with resources we released after processing
- But we required more resources than we have available on a different process
- Would we then continually check if we 
"""