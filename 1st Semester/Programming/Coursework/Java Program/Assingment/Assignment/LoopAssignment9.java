/**
 * This is a  description of class LoopAssignment9
 * Its all About printing the sum of first 100 natural number
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
public class LoopAssignment9 //creating class LoopAssignment9
{
    public static void main(String[] args){ //main method
        int a=0,sum=0; // declaring and initiallizing variables
        
        //using while loop
        while(a <=100){ //while a is equal or less than 100 the loop continues
            sum = sum + a; 
            a++; //a increases by 1
        }
        System.out.println("The sum is : "+ sum); //prints the sum 
        
    }
}
