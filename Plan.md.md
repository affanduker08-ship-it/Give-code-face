START

//1. Get your user input  
Print “Mobile money fee calculator”  
Input amount

//2. Input validation for negative or zero amounts  
If amount \<=0 then  
   Print “error: amount must be greater than zero”  
Else  
// 3\. Fee bands( chained conditional)  
If amount \<= 100 then  
    fee= amount \* 0.01  
    Category \= “low”  
Else if  amount \<= 1000 then  
       Fee \= 5.00  
       Category \= “medium”  
Else   
     Fee \= 10.00  
     Category \= high  
ENDIF

//4. Logical check  for off- network surcharge  
Input same\_network  
If same\_network \== “no” and amount \> 500 then  
    Fee \= fee \+ 3.00  
    Print “cross- network” fee added.”  
ENDIF

//5. Arithmetic calculation for total  
Total \= amount \+ fee

// 6\. Display final output  
Print category  
Print fee  
Print total

