#include <stdio.h>

int main()
{
    int marks[10];
    int i;
    int total = 0;
    int highest, lowest;
    float average;

    // Input marks
    printf("Enter marks of 10 students:\n");

    for(i = 0; i < 10; i++)
    {
        printf("Student %d: ", i + 1);
        scanf("%d", &marks[i]);

        total = total + marks[i];
    }

    // Assume first mark is highest and lowest
    highest = marks[0];
    lowest = marks[0];

    // Find highest and lowest
    for(i = 1; i < 10; i++)
    {
        if(marks[i] > highest)
        {
            highest = marks[i];
        }

        if(marks[i] < lowest)
        {
            lowest = marks[i];
        }
    }

    // Calculate average
    average = total / 10.0;

    // Display results
    printf("\n----- Class Statistics -----\n");
    printf("Total Marks = %d\n", total);
    printf("Average Marks = %.2f\n", average);
    printf("Highest Score = %d\n", highest);
    printf("Lowest Score = %d\n", lowest);

    return 0;
}