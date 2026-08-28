#include<stdio.h>

typedef struct
{
    int id;
    char name[50];
    float salary;
} employee;

int main()
{
    employee emp[3];

    for(int i = 0; i < 3; i++)
    {
        printf("\nEnter ID: ");
        scanf("%d", &emp[i].id);

        printf("Enter Name: ");
        scanf("%s", emp[i].name);

        printf("Enter Salary: ");
        scanf("%f", &emp[i].salary);
    }

    printf("\nEmployee Details:\n");

    for(int i = 0; i < 3; i++)
    {
        printf("\nEmployee %d\n", i + 1);
        printf("ID: %d\n", emp[i].id);
        printf("Name: %s\n", emp[i].name);
        printf("Salary: %.2f\n", emp[i].salary);
    }

    return 0;
}