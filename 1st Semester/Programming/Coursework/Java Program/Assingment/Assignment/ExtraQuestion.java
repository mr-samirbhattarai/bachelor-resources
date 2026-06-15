/**
 * This is a  description of class ExtraQuestion
 * In this program input is taken from the user between 1 and 10 and shows the sum of entered numbers
 * If the user enters a number greater than 10 and less than 1 the program exits and shows the sum of entered numbers
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package
public class ExtraQuestion //creating class ExtraQuestion
{
    public static void main(String[] args){ //main method
        Scanner input= new Scanner(System.in); // creating Scanner class object to take input from user
        int i=1; //declaring and initillizing variable
        int sum=0; //declaring and initillizing variable
        
        while(i<=10){  //i starts from 1 and goes upto 10
        
            System.out.println("Enter numbers between 1 to 10"); //taking output fron user
            int a= input.nextInt();
            
            //using a break statement to exit the loop
            if((a<1) ||(a>10)){ //if a is less than 1 and greater than 10 then the loop stops 
                System.out.println("Error 101! You Entered invalid number"); 
                break; 
            }
            
            sum = sum + a ; 
            
            i++;  //i increases by 1 
        }
       
        System.out.println("The sum is: "+ sum ); //prints the output sum
    }

}
