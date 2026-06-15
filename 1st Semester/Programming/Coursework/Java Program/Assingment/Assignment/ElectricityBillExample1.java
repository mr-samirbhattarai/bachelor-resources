
import java.util.Scanner; // importing  class Scanner from java util package// create class ElectricityBillExample1 to calculate electricity bill  
class ElectricityBillExample1   
{   
    // main() method start  
    public static void main(String args[])   
    {     
        Scanner input=new Scanner(System.in); // creating Scanner class object to take input from user 
        
        // declare and initialize variable units  
           System.out.println("Enter the unit of electricity:");
        double units=input.nextDouble(); 
        // variable to calculate electricity bill to pay  
        double billToPay = 0;  
        // check whether units are less than 100  
        if(units < 50)  
        {  
            billToPay = units * 0.50;  
        }  
        // check whether the units are less than 300  
        else if(units < 150){  
            billToPay = 50 * 0.50 + (units - 50) * 0.80;  
        }  
        // check whether the units are greater than 300  
        else if(units < 250)  
        {  
            billToPay =50 * 0.50 + 100 * 0.80 + (units - 150) * 1.30;  
        } else if(units > 250)  
        {  
            billToPay =50 * 0.50 + 100 * 0.80 + 100 * 1.30 + (units - 250) * 1.70;  
        }  
        System.out.println("The electricity bill for " +units+ " is : " + billToPay);   
    }   
}  