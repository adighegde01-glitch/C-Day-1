#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main()
{
    char password[100];
    int upper = 0, lower = 0, digit = 0, special = 0, i;

    printf("Enter password: ");
    scanf("%s", password);

    if (strlen(password) < 8)
    {
        printf("Invalid Password\n");
        printf("Password must contain at least 8 characters.");
        return 0;
    }

    for (i = 0; password[i] != '\0'; i++)
    {
        if (isupper(password[i]))
            upper = 1;
        else if (islower(password[i]))
            lower = 1;
        else if (isdigit(password[i]))
            digit = 1;
        else
            special = 1;
    }

    if (upper && lower && digit && special)
        printf("Valid Password");
    else
        printf("Invalid Password");

    return 0;
}