/**
 * This is a  description of class LoopAssignment2
 * Its all About calculating the sum of two numbers
 * Input is taken from the user and their sum is displayed
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package

public class LoopAssignment2 //creating class LoopAssignment2
{
    public static void main(String[] args){ //main method
        Scanner input= new Scanner(System.in); // creating Scanner class object to take input from user  

        System.out.println("Enter first number: "); //taking input from user
        int a = input.nextInt();

        System.out.println("Enter second number: "); //taking input from user
        int b = input.nextInt();

        System.out.println("The sum is "+ (a+b)); //this prints sum according to input form user
    }

}
