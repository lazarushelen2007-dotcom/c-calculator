# include <stdio.h>

int main(){
    //Shopping cart program
char item[50] = "";
float price = 0.0f;
int quantity = 0;
char currency[3] = "N$";
float total = 0.0f;

printf("Enter the item name: ");
fgets(item, sizeof(item), stdin);
//fgets is used to read a string from the user input, including spaces, and store it in the item variable. It reads up to sizeof(item) - 1 characters and adds a null terminator at the end.
//The reason we use fgets instead of scanf is because scanf stops reading input at the first whitespace character, so if the user enters an item name with spaces, only the first word will be stored in the item variable. fgets allows us to read the entire line of input, including spaces.

printf("what is the price for each item? ");
scanf("%f", &price);

printf("How many items do you want to buy? ");
scanf("%d", &quantity);

total = price * quantity;
printf("%s%.2f\n", currency, total);
//the format specifier for char is %c, and it only prints one character, so the reason our out put for total was just N is because we used %c instead of %s (which is for strings) for the currency variable.

printf("You have purchased %d %s for a total of %s%.2f\n", quantity, item, currency, total);

printf("Thank you for shopping with us!\n");

    return 0;
}