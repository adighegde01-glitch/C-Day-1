#include <stdio.h>

int maximumWealth(int accounts[][10], int rows, int cols)
{
    int maxWealth = 0;

    for (int i = 0; i < rows; i++)
    {
        int sum = 0;

        for (int j = 0; j < cols; j++)
        {
            sum += accounts[i][j];
        }

        if (sum > maxWealth)
        {
            maxWealth = sum;
        }
    }

    return maxWealth;
}

int main()
{
    int rows, cols;

    printf("Enter number of customers: ");
    scanf("%d", &rows);

    printf("Enter number of banks: ");
    scanf("%d", &cols);

    int accounts[10][10];

    printf("Enter the wealth details:\n");

    for (int i = 0; i < rows; i++)
    {
        for (int j = 0; j < cols; j++)
        {
            scanf("%d", &accounts[i][j]);
        }
    }

    int result = maximumWealth(accounts, rows, cols);

    printf("Richest Customer Wealth = %d\n", result);

    return 0;
}