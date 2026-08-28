#include <stdio.h>

int main()
{
    int customers, banks;
    int accounts[100][100];
    int maxWealth = 0;

    printf("Enter number of customers: ");
    scanf("%d", &customers);

    printf("Enter number of banks: ");
    scanf("%d", &banks);

    printf("Enter the wealth details:\n");

    for (int i = 0; i < customers; i++)
    {
        for (int j = 0; j < banks; j++)
        {
            scanf("%d", &accounts[i][j]);
        }
    }

    for (int i = 0; i < customers; i++)
    {
        int wealth = 0;

        for (int j = 0; j < banks; j++)
        {
            wealth += accounts[i][j];
        }

        if (wealth > maxWealth)
        {
            maxWealth = wealth;
        }
    }

    printf("Richest Customer Wealth = %d\n", maxWealth);

    return 0;
}