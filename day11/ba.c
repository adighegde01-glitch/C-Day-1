#include <stdio.h>

int main() {
    float balance = 1000.0, amount;
    int choice;

    FILE *logfile;
    logfile = fopen("errorlog.txt", "a");

    do {
        printf("\n--- Banking System ---\n");
        printf("1. Deposit\n");
        printf("2. Withdraw\n");
        printf("3. Check Balance\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1:
                printf("Enter deposit amount: ");
                scanf("%f", &amount);

                if (amount <= 0) {
                    printf("Invalid amount!\n");
                    fprintf(logfile, "Error: Invalid deposit amount %.2f\n", amount);
                } else {
                    balance += amount;
                    printf("Deposit successful.\n");
                }
                break;

            case 2:
                printf("Enter withdrawal amount: ");
                scanf("%f", &amount);

                if (amount <= 0) {
                    printf("Invalid amount!\n");
                    fprintf(logfile, "Error: Invalid withdrawal amount %.2f\n", amount);
                }
                else if (amount > balance) {
                    printf("Insufficient balance!\n");
                    fprintf(logfile,
                            "Error: Withdrawal failed. Requested %.2f, Balance %.2f\n",
                            amount, balance);
                }
                else {
                    balance -= amount;
                    printf("Withdrawal successful.\n");
                }
                break;

            case 3:
                printf("Current Balance = %.2f\n", balance);
                break;

            case 4:
                printf("Thank you!\n");
                break;

            default:
                printf("Invalid choice!\n");
                fprintf(logfile, "Error: Invalid menu choice %d\n", choice);
        }

    } while (choice != 4);

    fclose(logfile);

    return 0;
}