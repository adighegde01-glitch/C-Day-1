#include<stdio.h>
float calculateBill(int units)
{
    float bill;
    if(units<=100)
    {
        bill = units *1.5;
    }
    else if(units<=200)
    {
        bill=(100*1.5)+((units-100)*2);
    }
    else
    {
        bill=(100*1.5)+(100*2)+((units-200)*3);
    }
    return bill;
}
int main()  
{
    int units;
    float bill;
    printf("Enter the number of units consumed:");
    scanf("%d",&units);
    bill=calculateBill(units);
    printf("Electricity Bill:%.2f",bill);
    return 0;
}