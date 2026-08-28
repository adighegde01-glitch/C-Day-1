#include <stdio.h>

int main() {
    FILE *fp;
    int choice;
    float balance = 1000, amount;

    fp = fopen("log.txt", "a");

    if (fp == NULL) {
        printf("Cannot open file.\n");
        return 1;
    }

    do {
        printf("\n1.Deposit\n2.Withdraw\n3.Check Balance\n4.Exit\n");
        printf("Enter choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("Enter amount to deposit: ");
                scanf("%f", &amount);
                balance += amount;
                fprintf(fp, "Deposited: %.2f\n", amount);
                break;

            case 2:
                printf("Enter amount to withdraw: ");
                scanf("%f", &amount);

                if (amount <= balance) {
                    balance -= amount;
                    fprintf(fp, "Withdrawn: %.2f\n", amount);
                } else {
                    printf("Insufficient balance!\n");
                    fprintf(fp, "Failed Withdrawal: %.2f\n", amount);
                }
                break;

            case 3:
                printf("Balance = %.2f\n", balance);
                break;

            case 4:
                printf("Thank You!\n");
                break;

            default:
                printf("Invalid choice!\n");
        }

    } while (choice != 4);

    fclose(fp);

    return 0;
}