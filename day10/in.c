#include <stdio.h>
#include <stdlib.h>

struct Product {
    int id;
    char name[50];
    int quantity;
    float price;
};

void addProduct() {
    FILE *fp;
    struct Product p;

    fp = fopen("inventory.dat", "ab");

    printf("Enter Product ID: ");
    scanf("%d", &p.id);

    printf("Enter Product Name: ");
    scanf("%s", p.name);

    printf("Enter Quantity: ");
    scanf("%d", &p.quantity);

    printf("Enter Price: ");
    scanf("%f", &p.price);

    fwrite(&p, sizeof(p), 1, fp);
    fclose(fp);

    printf("Product added successfully!\n");
}

void displayProducts() {
    FILE *fp;
    struct Product p;

    fp = fopen("inventory.dat", "rb");

    if (fp == NULL) {
        printf("No records found!\n");
        return;
    }

    printf("\nID\tName\tQuantity\tPrice\n");
    printf("--------------------------------------\n");

    while (fread(&p, sizeof(p), 1, fp)) {
        printf("%d\t%s\t%d\t\t%.2f\n",
               p.id, p.name, p.quantity, p.price);
    }

    fclose(fp);
}

void searchProduct() {
    FILE *fp;
    struct Product p;
    int id, found = 0;

    fp = fopen("inventory.dat", "rb");

    if (fp == NULL) {
        printf("No records found!\n");
        return;
    }

    printf("Enter Product ID to search: ");
    scanf("%d", &id);

    while (fread(&p, sizeof(p), 1, fp)) {
        if (p.id == id) {
            printf("\nProduct Found!\n");
            printf("ID: %d\n", p.id);
            printf("Name: %s\n", p.name);
            printf("Quantity: %d\n", p.quantity);
            printf("Price: %.2f\n", p.price);
            found = 1;
            break;
        }
    }

    if (!found)
        printf("Product not found!\n");

    fclose(fp);
}

int main() {
    int choice;

    do {
        printf("\n===== Inventory Management System =====\n");
        printf("1. Add Product\n");
        printf("2. Display Products\n");
        printf("3. Search Product\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                addProduct();
                break;
            case 2:
                displayProducts();
                break;
            case 3:
                searchProduct();
                break;
            case 4:
                printf("Exiting...\n");
                break;
            default:
                printf("Invalid choice!\n");
        }
    } while (choice != 4);

    return 0;
}