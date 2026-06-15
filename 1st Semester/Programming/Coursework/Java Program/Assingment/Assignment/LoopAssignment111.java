/**
 * This is a  description of class LoopAssignment1
 * Its all About taking input from user and printing whether the number is prime or not 
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package
public class LoopAssignment111{ //creating class LoopAssignment11
    public static void main(String args[]){ //main method
        Scanner input = new Scanner(System.in); // creating Scanner class object to take input from user
        int i; //declaring variable 
        int n=1; //declaring and initallization variable 
        for(i=0;i<10;i++){ 
            
            //taking input from user
            System.out.println("Enter a number");
            n =input.nextInt();
            
            //using if else condition to check for suitable condition
            if((n==1)||(n==0)||((n>2)&&(n%2==0))||((n>3) &&(n%3==0))||((n>5)&&(n%5==0))||((n>7)&&(n%7==0))||((n>13)&&(n%13==0))){
                System.out.println("not prime");
            }else {
                System.out.println("Is prime");
            }
        }
    }
}

