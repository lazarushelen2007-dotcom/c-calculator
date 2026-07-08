# include <stdio.h>

int main(){
    //Shopping cart program
char item[50] = "";
float price = 0.0f;
int quantity = 0;
char currency = 'N$';
float total = 0.0f;

printf("Enter the item name: ");
fgets(item, sizeof(item), stdin);

printf("what is the price for each item? ");
scanf("%f", &price);

printf("How many items do you want to buy? ");
scanf("%d", &quantity);

total = price * quantity;
printf("%f", total);



    return 0;
}