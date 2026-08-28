#include <stdio.h>

int missingNumber(int nums[], int size) {
    int n = size;
    int totalSum = n * (n + 1) / 2;
    int arraySum = 0;

    for (int i = 0; i < size; i++) {
        arraySum += nums[i];
    }

    return totalSum - arraySum;
}

int main() {
    int nums[] = {3, 0, 1};
    int size = sizeof(nums) / sizeof(nums[0]);

    int missing = missingNumber(nums, size);

    printf("Missing Number = %d\n", missing);

    return 0;
}