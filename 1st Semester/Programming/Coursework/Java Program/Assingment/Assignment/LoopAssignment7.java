/**
 * This is a  description of class LoopAssignment7
 * Its all About weather a number is even or odd for first 10 numbers
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package

public class LoopAssignment7 //creating class LoopAssignment7
{
    public static void main(String[] args){ //main method
        
        Scanner input= new Scanner(System.in); // creating Scanner class object to take input from user
        //using for loop
        for(int i=1;i<=10;i++){ //i starts from 1 and goes upto 10 increasing by 1
            System.out.print(i+" -");
            
            //using if else condition to check suitable condition
            if (i%2==0){ //if any number divided by 2 gives 0 than it prints Even
                System.out.println("Even");
            }
            else{ //if the if condition is not satisfied it prints odd
                System.out.println("Odd");
            }
        }
    }
}
