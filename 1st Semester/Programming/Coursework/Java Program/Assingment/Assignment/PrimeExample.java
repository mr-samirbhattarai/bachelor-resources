import java.util.Scanner;
public class PrimeExample{  
 public static void main(String args[]){
Scanner input = new Scanner(System.in);  
  
System.out.println("Enter a number");
 int a =input.nextInt();
 int b=0,i;    
  for(i=1;i<=10;i++){
      if(a%i==0){
      b=b+1;    
      }
    }if (b==2){
        System.out.println("yes it is a prime ");
    }
    else{
        System.out.println("not");
    }
  }
}
  