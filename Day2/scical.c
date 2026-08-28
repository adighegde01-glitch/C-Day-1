#include<Stdio.h>
#include<math.h>
int main()
{
    int choice;
    double num1,num2,result;
    
    printf("====SCIENTIFIC CALCULATOR====\n");

    do
    {
        printf("\n1. Addition");
        printf("\n2. Subtraction");
        printf("\n3. Multiplication");
        printf("\n4. Division");
        printf("\n5. Square Root");
        printf("\n6. Power");
        printf("\n7. Sin");
        printf("\n8. Cos");
        printf("\n9. Tan");
        printf("\n10. Exit");

        printf("\n Enter your choice:");
        scanf("%d",&choice);

        switch (choice)
        {
            case 1:
            printf("Enter two numbers:");
            scanf("%lf %lf",&num1 , &num2);
            result = num1+ num2;
            printf("Result: %.21f",result);
            break;

            case 2:
            printf("Enter two numbers:");
            scanf("%lf %lf",&num1 , &num2);
            result=num1 - num2;
            printf("Result: %.21f",result);
            break;

            case 3:
            printf("Enter the two numbers:");
            scanf("%lf %lf",&num1,&num2);
            result=num1*num2;
            printf("Result:%.21f",result);
            break;

            case 4:
            printf("Enter the two numbers:");
            scanf("%lf %lf",&num1 , &num2);
            if(num2 !=0)
             printf("Result = %.2lf\n", num1 / num2);

            else
            printf("Division by zero not possible!\n");
            break;

            case 5:
            printf("Enter a number:");
            scanf("%lf %lf",&num1,&num2);
            result=sqrt(num1);
            printf("Result = %.21f\n",result);
            break;

            case 6:
            printf("Enter base and power:");
            scanf("%lf %lf",&num1,&num2);
            result=pow(num1,num2);
            printf("Result = %.21f\n",result);

            case 7:
            printf("Enter angle in radians:");
            scanf("%lf",&num1);
            result=sin(num1);
            printf("Result = %.21f\n",result);
            break;

            case 8:
            printf("Enter angle in radians: ");
            scanf("%lf", &num1);
            result = cos(num1);
            printf("Result = %.2lf\n", result);
            break;


            case 9:
            printf("Enter angle in radians:");
            scanf("%lf",&num1);
            result=tan(num1);
            printf("Result = %.21f\n",result);
            break;

            case 10:
            printf("Calculator closed.\n");
            break;

            default:
            printf("Invalid choice!\n");
        }   
    } while(choice !=10);

    return 0;
}