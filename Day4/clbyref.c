#include<stdio.h>
void change(int *x)
{
    *x=100;
    //printf("%d",)
}
int main(){
    int num=10;
    change (&num);
    printf("%d",num);
    return 0;
}