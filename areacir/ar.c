#include<stdio.h>
float areaCircle(float radius)
{
    return 3.14 *radius *radius;
}
int main()
{
    float radius,area;
    printf("Enter the radius of the circle:");
    scanf("%f",&radius);
    area=areaCircle(radius);
    printf("Area of the circle:%.2f",area);
    return 0;
}