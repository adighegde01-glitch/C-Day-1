#include<stdio.h>
#include<string.h>
int main()
{
    /*char name[]="ADI";
    printf("%s",name);
    return 0;*/
    char source[]="Hello";
    char target[20];
    strcpy(target,source);
    printf("%s\t",target);
    printf("%s\t",source);

    return 0;
}