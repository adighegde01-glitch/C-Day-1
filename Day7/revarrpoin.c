#include<stdio.h>
int main()
{

    char str[]="HEllo";
    char *start=str;
    char *end=str+4;
    while(str<end)
    {
        int temp= *start;
        *start= *end;
        *end=temp;

        start++;
        end--;
    }
    printf("%s\t",str);
    
}