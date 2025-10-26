
def is_safe(levels):
    
    for i in range(len(levels)-1):
        diff= levels[i+1]-levels[i]
        
        if diff ==0 or abs(diff) > 3:
            return False  
        
        if i==0:
            increasing= diff > 0
            
        if (diff<0 and increasing) or (diff > 0 and not increasing) :
            return False
                    
    return True


with open("input.txt", "r") as file:
    lists = [list(map(int, line.strip().split())) for line in file]
    
    
    
#Part 1
 
safe_reports=0
for levels in lists:
    
    if is_safe(levels): safe_reports += 1
    
print(f"Number of safe reports: {safe_reports}")
    
    
#Part 2

safe_reports=0
for levels in lists:
    
    if is_safe(levels): safe_reports += 1
    else:      
        for i in range(len(levels)):   
            
            temp_levels= levels.copy()
            del temp_levels[i]
            if is_safe(temp_levels): 
                safe_reports += 1
                break

print(f"Number of safe reports with Problem Dampener: {safe_reports}")

