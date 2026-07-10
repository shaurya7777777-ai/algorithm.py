n=4
print("=== Counting Game Points(n=",n,"rounds)===")
print()
total = n*(n + 1)//2
print("Formula way:total=",total,"I steps=1")
total = 1
steps =1
for round_num in range(1,n+1):
    total+=round_num
    steps+=1
    print("loop way  :total =",total,"I steps=",steps)
total = 0
steps =0
print("loop way  :total =",total,"I steps=",steps)
total+=1
steps+=1
print("nested loop :total =",total,"I steps=",steps)
n=10
nested_step=0
for round_num in range(1,n+1):
    for point in range(1,round_num+1):
       nested_step+=1
print()
print("===now with n=",n,"rounds===")
print("formula way:steps= 1   (always just 1!)")
print("loop way  :steps=",n)
print("nested loop :steps=",nested_step,"(grows much faster!)")
print()
print("same answer-but very different costs.that is time complexity!")





      
      
