/**
 * This is a  description of class LoopAssignment13
 * Its all About p to print the Fibonacci sequence up to the first 10 terms
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
public class LoopAssignment13{ //creating class LoopAssignment13
    
    public static void main(String[] args){ //main method
    int i=1;  //declaring and initillizing variable
    int a=0;  //declaring and initillizing variable
    int b=1;  //declaring and initillizing variable
    int c;    //declaring variable
    System.out.println(b); //prints b
    
    //using while loop
    while (i<=10){  //i starts from 1 and goes upto 10
        c=a + b;  
        System.out.println(c); //prints output c
        a=b;
        b=c;
        i++; //i increases by 1
        
    }
    }
}
