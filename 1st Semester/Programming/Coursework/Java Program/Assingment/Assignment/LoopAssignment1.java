/**
 * This is a  description of class LoopAssignment1
 * Its all About Area of rectangle, square and circle using their respective formula
 * Input is taken from the user and the area is displayed
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package

public class LoopAssignment1 //creating class LoopAssignment1
{
    public static void main(String[] args){ //main method
        
        Scanner input=new Scanner (System.in); // creating Scanner class object to take input from user 
            
        
        
            // Rectangle
            System.out.println("Rectangle"); //pritns Rectangle
            
            System.out.println("Enter Length: "); //taking input(length) from user 
            double l=input.nextDouble();    
            
            System.out.println("Enter Breadth: "); //taking input(breadth) from user
            double b=input.nextDouble();
            
            
            System.out.println("Area of Rectangle: "+(l*b)); //this print area of rectangle using the formula 
            
            
            // Square
            System.out.println("Square"); //prints Square
            
            System.out.println("Enter Length: "); //taking input(length) from user
            l =input.nextDouble();
            
             
            System.out.println("Area of Square: "+(l*l)); //this print area of square using the formula
            
            
            
            // Circle
            double pi=3.14; // declaring and initillizing value for variable pi which is 3.14
            
            System.out.println("Circle"); //prints Cicle
            
            System.out.println("Enter radius: "); //taking input(radius) from user
            double r= input.nextDouble();
            
            System.out.println("Area of Circle: "+(pi*r*r)); //this print area of square using the formula
        
    }
}

