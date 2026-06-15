 
/**
 * This is a  description of class LoopAssignment11
 * Its all About taking input from user and printing whether the number is prime or not 
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
import java.util.Scanner; //importing  class Scanner from java util package

public class LoopAssignment11{ //creating class LoopAssignment11
    
    public static void main(String[] args) { //main method
        
        Scanner s = new Scanner(System.in); // creating Scanner class object to take input from user
        
        System.out.print("Enter a number : "); //taking input from user
        int n = s.nextInt();
        //using if else condition to check for suitable condition
        if (isPrime(n)) { 
            System.out.println(n + " is a prime number");
        } else {
            System.out.println(n + " is not a prime number");
        }
    }
    public static boolean isPrime(int n) {  //creating boolean method
        //using boolean to check the condition
        if (n<= 1) { //if n is less than 1 than the condition is false
            return false;
        }
        //using for loop
        for (int i = 2; i< n; i++) {
            if (n % i == 0) {
                return false;}
            }
            return true;
        }
    }
