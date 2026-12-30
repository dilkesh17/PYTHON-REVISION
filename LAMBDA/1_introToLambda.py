# lambda argument : expresions
add10=lambda x:x+10 # takes argument then return 
print(add10(4)) # gives 14

# exampl2 
CartesianPoints=[(1,6),(5,-1),(7,-9),(16,-4)]
points=sorted(CartesianPoints,key=lambda x : x[1]) #  got sorted with the seocnd number like the y axis coordinates 
print(points)
points=sorted(CartesianPoints,key=lambda x : x[0]+x[1]) #  got sorted with the sum of the both coordinates
print(points)

