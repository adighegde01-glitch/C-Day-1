#include <stdio.h>

int pivotIndex(int nums[], int size)
{
    int totalSum = 0;
    int leftSum = 0;

    // Calculate total sum
    for (int i = 0; i < size; i++)
    {
        totalSum += nums[i];
    }

    // Find pivot index
    for (int i = 0; i < size; i++)
    {
        int rightSum = totalSum - leftSum - nums[i];

        if (leftSum == rightSum)
        {
            return i;
        }

        leftSum += nums[i];
    }

    return -1;
}

int main()
{
    int size;

    printf("Enter the size of the array: ");
    scanf("%d", &size);

    int nums[size];

    printf("Enter the elements of the array:\n");
    for (int i = 0; i < size; i++)
    {
        scanf("%d", &nums[i]);
    }

    int result = pivotIndex(nums, size);

    printf("Pivot Index = %d\n", result);

    return 0;
}