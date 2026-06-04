#include<stdio.h>
int main()
{
    int choice;
    float balance=1000.0,amount;

    do
    {
        printf("\n====ATM MENU====\n");
        printf("1.Check Balance\n");
        printf("2.Deposit Money\n");
        printf("3.Withdraw Money\n");
        printf("4.Exit\n");
        printf("Enter your choice:");
        scanf("%d",&choice);

        switch(choice)
        {
            case 1:
            printf("Your Current Balance:%2f\n",balance);
            break;

            case 2:
            printf("Enter the amount to deposit:");
            scanf("%f",&amount);

            balance=balance+amount;
            printf("Amount deposited successfully. Current Balance:%2f\n",balance);
            break;

            case 3:
            printf("Enter the amount to withdraw:");
            scanf("%f",&amount);
            if(amount<=balance)
            {
                balance=balance-amount;
                printf("Amount withdrawn successfully. Current Balance:%2f\n",balance);
            }
            else
            {
                printf("Insufficient balance. Current Balance:%2f\n",balance);
            }
            break;

            case 4:
            printf("Thank you for using the ATM. Goodbye!\n");
            break;

            default:
            printf("Invalid choice. Please try again.\n");
        }
    } while(choice!=4);
    return 0;
}