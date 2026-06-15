/**
 * This is a  description of class LoopAssignment3
 * Its all About calculating the amount of electricity bill using applied condition 
 * Unit of electricity consumer is taken from the user and the total amount is displayed
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */

import java.util.Scanner; // importing  class Scanner from java util package

public class LoopAssignment999{  //creating class LoopAssignment3

    public static void main(String[] args){ //main method
        
        Scanner input=new Scanner(System.in); // creating Scanner class object to take input from user 
        
        // Taking input from user
        System.out.println("Enter the unit of electricity:");
        double unit=input.nextDouble();
        
        double price=0; // declaring variable 
        double total_price; // declaring variable 
        
        // using if conditing to identify suitable condition
        if(unit<=50){
            price=unit*0.50;  // calculate amount for unitequal or  less than 50
        }
        else if(unit<=150){
            price =50*0.50+((unit-50)*0.80); // calaualte amount for unit equal or less than 150
        }
        else if(unit<=250){
            for(unit=0;unit<=50;unit++){
                price = unit*0.50;
            }
            for(unit=50;unit<=150;unit++){
                price = (unit-50)*0.80;
            }for(unit=150;unit<=250;unit++){
                price = (unit-150)*1.30;
            }// calaualte amount for unit equal or less than 250
        }
        else{
            for(unit=0;unit<=50;unit++){
                price = unit*0.50;
            }
            for(unit=50;unit<=150;unit++){
                price = (unit-50)*0.80;
            }for(unit=150;unit<=250;unit++){
                price = (unit-150)*1.30;
            }
            for(unit=250;unit<250;unit++){
                price = (unit-150)*1.70;
            }// calaualte amount for unit greater than 250
        }
        total_price=(price*0.2)+price; // calculating total price 
        System.out.println("Electricity bill is "+total_price); //this prints electricity bill including surcharges
    }
}