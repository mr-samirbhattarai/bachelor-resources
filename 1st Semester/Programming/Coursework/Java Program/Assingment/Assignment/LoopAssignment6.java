
/**
 * This is a  description of class LoopAssignment6
 * Its all About determining the grade of student 
 * Marks obtained by student is taken as input ans the grade is displayed 
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package
public class LoopAssignment6 //creating class LoopAssignment6
{
    public static void main(String[] args){ //main method
        Scanner input=new Scanner(System.in);  // creating Scanner class object to take input from user
            
        System.out.println("Enter your obtained marks: ");//taking input from user
        double marks =input.nextDouble();
        
        // using if else if condition to check suitable condition
        if ((marks >= 80) &&(marks <= 100)){ //if marks is between 80 and 100
            System.out.println("Your Grade is A"); 
        }
        else if ((marks >= 60) &&(marks < 80)){ //if marks is between 60and 80
            System.out.println("Your Grade is B");
        }
        else if ((marks >= 50) && (marks < 60)){ //if marks is between 50and 60
            System.out.println("Your Grade is C");
        }
        else if ((marks >= 40) && (marks < 50)){ //if marks is between 40and 50
            System.out.println("Your Grade is D");
        }
        else if ((marks >= 0) && (marks < 40)){ //if marks is less than 40
            System.out.println("Your Grade is F");
        }
        else // if user input invalid marks i.e negative number or number greater than 100
            System.out.println("Error! Please enter valid marks.");
    }
}
