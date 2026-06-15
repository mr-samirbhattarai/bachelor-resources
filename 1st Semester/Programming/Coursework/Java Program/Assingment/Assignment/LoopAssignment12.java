
/**
 * This is a  description of class LoopAssignment12 
 * Its all About printing odd numbers s between 1 and 20 and using a continue statement to skip the even numbers
 * @author (Samir Bhattarai)
 * @version (1.0.0)
 * Date: 2023 December 13
 */
public class LoopAssignment12 //creating class LoopAssignment12
{
    public static void main(String[] args){ //main method
        
        //using for loop
        for(int i=0;i<=20;i++){ //i starts from 0 and goes upto 20
            
            //using continue statement to skip the even numbers
            if(i%2==0){ 
                continue;
            }
            System.out.println(i); //prints the value of i
        }
    }
}
