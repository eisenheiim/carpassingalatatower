
tower_width = int(input("Enter tower width: "))
tower_height = int(input("Enter tower height: "))
car_width = int(input("Enter car width: "))
#---------------HOMEWORK STARTS BELOW---------------#
pict=[]
for i in range(tower_height+tower_height//2): #creating list for each row
    pict.append([])

for i in range(tower_width):  #creating "X" parts of the tower
    pict[0].extend(["X"])
for i in range(tower_width):
    pict[tower_height-1].extend(["X"])
for i in range(tower_height-2): #creating walls of the tower
    pict[i+1].append('|')
    for j in range(tower_width-2):
        pict[i + 1].append(' ')
    pict[i + 1].append('|')
n=0
m=tower_width-2
print(len(pict))


for i in range(tower_width // 2):  #creating roof of the tower
    pict[tower_height + i].extend([" "]*n + ["/"] + [" "]*m + ["\\"]+[" "]*n)
    m -= 2
    n += 1
4

print(pict[tower_height+1])

for i in range(20-tower_width): #adding blanks for the way before the car
    pict[3].extend([" "])


for i in range(car_width): #creating the car
    pict[3].extend(["="])

for i in range(20-tower_width):
    pict[4].extend([" "])
pict[4].append('(')
for i in range(car_width-2):
    pict[4].extend([" "])

pict[4].append(')')

for i in range(20-tower_width):
    pict[5].extend([" "])
for i in range(car_width):
    pict[5].extend(["="])
pict.reverse() #reversing the list to make the car at the bottom
#storing the corners of the tower to add them again after car passes the tower
a=pict[-4][0]
b=pict[-4][tower_width-1]
c=pict[-5][0]
d=pict[-5][tower_width-1]
e=pict[-6][0]
f=pict[-6][tower_width-1]
#checking if the tower is of height 4 to handle the roof corners differently
if pict[-6][0]==" ":
    e="/"
    f="\\"
    x=True

#moving the car across the tower
for i in range(20+car_width):
     if i==20-tower_width: #if car is 1 index near the tower, we ll remove towers's wall
         pict[-4].pop(tower_width-1)
         pict[-5].pop(tower_width-1)
         pict[-6].pop(tower_width-1)      
     elif i>=19: #if car comes to left-end side we start removing the index 0
         
              
         pict[-4].pop(0)
         
         pict[-5].pop(0)
         pict[-6].pop(0)
         
     elif i>20-tower_width:#if car get into tower, we start removing index 1
             if tower_height==4 and  i==21-tower_width: #handling roof corner for height 4 tower
                  pict[-6].pop(2)
             
                  
             if tower_height==4 and i==22-tower_width: #handling roof corner for height 4 tower
                  pict[-6].pop(1)
             if tower_height!=4: #handling roof corner for height >4 tower
                  pict[-6].pop(1)
             
             
             pict[-4].pop(1)
             pict[-5].pop(1)
             
     
     else: #if car is outside the tower, we are removing 1 index right of the tower's wall
         pict[-4].pop(tower_width)
         
         pict[-5].pop(tower_width)
         pict[-6].pop(tower_width)
    
        
     if i==20-tower_width+car_width: #if car finished passing the tower and fully in the tower, 
        #we add right-end side of the tower wall again
             if tower_height==4:                
                  pass
             else:
                  pict[-6].append(f)                          
             pict[-5].append(d)
             pict[-4].append(b)         
     if i>20-tower_width+car_width:#i am adding blanks for  the right-end side of the tower not to move
             
             if tower_height==4 and i==21-tower_width+car_width: #handling roof corner for height 4 tower
                  pict[-6].insert(2,"\\")
             else:
                  pict[-6].insert(-1," ")
             pict[-5].insert(-1," ")
             pict[-4].insert(-1," ")        
     if(i==18+car_width): # i am adding right-end side of the tower
          if tower_height ==4:
                  pict[-6][1]="/"  
     if(i==19+car_width): # i am adding left-end side of the tower
             if tower_height ==4:
                  pict[-6][1]="/" 
                  pict[-6][0]=" "
             else:
                  pict[-6][0]=e     
             
             pict[-5][0]=(c)
             pict[-4][0]=(a)
    
     for i in range(tower_height + tower_height // 2): #printing the picture
        x="".join(pict[i])
        print(x)
    
     
    


    







