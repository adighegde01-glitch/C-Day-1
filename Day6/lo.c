#include <stdio.h>
#include <string.h>

int main()
{
    int n, i, j;
    char str[10][100];

    printf("Enter number of strings: ");
    scanf("%d", &n);

    printf("Enter the strings:\n");
    for(i = 0; i < n; i++)
    {
        scanf("%s", str[i]);
    }


    for(i = 0; str[0][i] != '\0'; i++)
    {
        char ch = str[0][i];

        for(j = 1; j < n; j++)
        {
            if(str[j][i] != ch)
            {
                str[0][i] = '\0'; 
                printf("Longest Common Prefix: %s\n", str[0]);
                return 0;
            }
        }
    }

    printf("Longest Common Prefix: %s\n", str[0]);

    return 0;
}