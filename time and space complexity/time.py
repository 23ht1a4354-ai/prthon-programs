'''
analogy:

you are give with 2 programs it is generating
the same output

how will you decide which one to use?
1.faster program
2.less memory
3.efficient

#algorithmic complexity == efficiency

two types:
1.time complexity:faster results in google

2.space complexity:

                          
                          mark - zukerberg -->css 20kb
                          /              \
                         A=19kb         B=18kb
                          10LPA          30 LPA

                   DAU===> 200cr
                   70 lakhs --20 lakhs --50 lakhs

Time complexity?

time complexity measures how  the running time 





'''
#stop watch method:
import time

start = time.time()

for i in range(1,101):
    print(i)

print(time.time(-start))

'''
#problems in above technique

1.different systems diff time
2.different compilers/diff interpreters
3.background apps effect time
4.Internet/cpu/gpu/affect the performance
'''
#Technique-2 counting the num of operations

#not measures the time in seconds but counts operations

defc_to_f(c):
    return c*9/5+32

 # mul = 1
 # div = 1  
 # add =1  operations = 3

 def my sum(x)
      total = 0   #opp-1
      for i in range(x+1):
          total = total+i   #opp-2

      return total  

      #x ---> input

      # 1+2x  x=10 ---->21 operations

      '''
      #techmique-3
      notations:
      asymptotic notation

      1.big oh o(): calculate the upper bound(worst time complexity)
      2.omega notation: best case complexity
      3.theta : avg case complexity

      #Example : Linear search

      arr = [1,2,3,4,5,6,7]

      arr[0] == target # best case
      arr[4] == target # avg case
      arr[last] == target #worst case complexity

      big oh: worst time growth
      Focus:
      1.measurin the scalability
      2.machine independent
      3.focuses on growth
      4.ignores the hardware

      def my sum(x)
      total = 0   # 1 opp
      for i in range(x+1):
          total = total+i   #2 opp

      return total  

      #x ---> input

      # 1+2x  x=10 ---->21 operations

Big oh (rukes)
1.additive constants(remove)
    #1+2n  ---->2n

2.multiplicative cnstant (remove)
    #2n ---> n

    time complexity --> o(n)

    a = 10
    b = 20
    c= a+b

    Nested loops:
    for i in range(1,n+1):
        for j in range(i)
             print(i)


     Equation: n^2+n+10   ---> n^

     for i in range(1,100)
          print(i)
     for j in range(1,50)
         print (j)

         n+n

#practice:
1.n^2+10000n+3^1000

 o(n)

2.log(n)+n+4
0(n)
3.0.00001*n*log(n)+300n
o(n*logn)
4.2n^30+3^n
o(3^n)

#complexity time --> o(1)

_> same time always

arr=[10,20,30]
arr[i]

--> input increases and time stays constant

2.Linear time -->o(n)

for i in arr:
    print(i)

  #grows along with input

3.quadratic time --->o(n^2)
   
     Nested loops:
    for i in range(1,n+1):
        for j in range(i)
             print(i)

#outer loop runs n times and
inner loop runs n time with outerloops

4.logarithimic time --->o(log(n))

Best example:

binary search:

arr=[1,6,8,3,7,10]
arr=[1,3,6,7,8,10]

n/2 ==

#large inpu: smaller growth
#very efficient

5.lineratimic --->o(n log(n))
#better than quadratic
#used in industry

6.exponential :----> O(2^n)
very slow ,not much used

Example : recursive fibonacii
Dangerous for large input

while n>1:
   n = n//2

#loop dividing 2 ---> O(log(n))

##space complexity :  measures memory used by the algorithm

1.input space
2,auxillary space

example:
 
 a=10
 b=20

 constant space ---> o(1)

 example-2:

 arr =[0]*n

 linear space --->o(n)

 


 '''