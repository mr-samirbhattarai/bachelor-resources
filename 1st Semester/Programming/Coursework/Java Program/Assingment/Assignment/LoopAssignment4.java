/**
 * This is a  description of class LoopAssignment4
 * Its all About whether a triangle is equilateral, scalene, or isosceles triangle
 * In this program, length of three side of triangle is taken from the user and accordingly the type of triangle is displayed
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */

import java.util.Scanner; //importing  class Scanner from java util package
public class LoopAssignment4 //creating class LoopAssignment1
{
    public static void main(String[] args){ //main method
        
        Scanner input= new Scanner(System.in); // creating Scanner class object to take input from user 
        
        System.out.println("Enter the length of three sides"); //this prints Enter the length of three sides
        
        // taking input, length of first side of triangle from user
        System.out.println("Enter length of first side:");
        double a = input.nextDouble();
        
        // taking input, length of second side of triangle from user
        System.out.println("Enter length of second side:");
        double b = input.nextDouble();
        
        // taking input, length of third side of triangle from user
        System.out.println("Enter length of third side:");
        double c = input.nextDouble();
        
        //using if else if condition to check for suitable condition
        if(a==b && b==c ){ //if all sides a, b and c are equal
            System.out.println("Equilateral Triangle"); // prints equilateral triangle 
        }
        else if ((a==b && b!=c)||(b==c && a!=c ) ||(a==c && a!=b)){  //if any two sides are equal 
            System.out.println("Isosceles Triangle"); //prints isosceles triangle
        }
        else if (a!=b && b!=c){  // if no sides are equal
            System.out.println("Scalene Triangle"); //prints scalene triangle
        }
    }
}
