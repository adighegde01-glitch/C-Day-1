#include <stdio.h>

// Function declarations
float add(float a, float b)
{
    return a + b;
}

float subtract(float a, float b)
{
    return a - b;
}

float multiply(float a, float b)
{
    return a * b;
}

float divide(float a, float b)
{
    if (b == 0)
    {
        printf("Division by zero is not possible.\n");
        return 0;
    }
    return a / b;
}

int main()
{
    float num1, num2, result;
    int choice;

    // Function pointer declaration
    float (*operation)(float, float);

    printf("===== MENU DRIVEN CALCULATOR =====\n");
    printf("1. Addition\n");
    printf("2. Subtraction\n");
    printf("3. Multiplication\n");
    printf("4. Division\n");

    printf("Enter your choice: ");
    scanf("%d", &choice);

    printf("Enter two numbers: ");
    scanf("%f %f", &num1, &num2);

    switch (choice)
    {
        case 1:
            operation = add;
            break;

        case 2:
            operation = subtract;
            break;

        case 3:
            operation = multiply;
            break;

        case 4:
            operation = divide;
            break;

        default:
            printf("Invalid Choice!\n");
            return 0;
    }

    // Calling function using function pointer
    result = operation(num1, num2);

    printf("Result = %.2f\n", result);

    return 0;
}