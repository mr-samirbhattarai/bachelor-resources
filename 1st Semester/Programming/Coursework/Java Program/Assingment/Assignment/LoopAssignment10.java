/**
 * This is a  description of class LoopAssignment10
 * Program to determine if a year is leap or not taking reference 2000 AD is a leap year
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package
public class LoopAssignment10 //creating class LoopAssignment10
{
    public static void main(String[] args){ //main method
        Scanner input= new Scanner(System.in); // creating Scanner class object to take input from user 

        System.out.println("Enter Year");//taking input from user
        int year = input.nextInt();
        
        //using if else condition to check for suitable condition
        //if a year is divisible by 4 but not by 100 or divisible by 400 than it is a leap year
        if((year%4==0)||(year%400==0)){  
            System.out.println(year+ " is a leap year");
        }else {
        System.out.println(year+" is not a leap year");
        }
    }
}
