#include<stdio.h>
#include<string.h>
int main()
{
    char name[60];
    printf("Enter the name:");
    fgets(name,50,stdin);
    printf("Name:%s",name);
    return 0;
}