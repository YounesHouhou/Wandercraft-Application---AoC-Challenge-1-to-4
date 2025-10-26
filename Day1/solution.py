import numpy as np


# Read and get lists from the txt file

lists = np.loadtxt("input.txt", dtype=int)

left= lists[:,0]
right= lists[:,1]

# Part 1 
 
left.sort()
right.sort()

# sum the distance between each pair of the sorted lists
total_distance =  sum(abs(l-r) for l,r in zip(left,right))

print(f"Total distance of {total_distance}")

# Part 2

similarity_score = 0

for l in left:
    count= sum(right==l)
    similarity_score += l*count
    
print(f"Similarity score: {similarity_score}")
