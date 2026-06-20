# include <stdio.h>

int main(){

    int  marks[5];
    char names[5][50];

names[0] = "John";
names[1] = "Sarah";
names[2] = "Jessica";
names[3] = "Martha";
names[4] = "Wilhelmina";


for (int i = 0; i < 5; i++) {
    // ask for name
    //ask for mark
   // printf("name[0] %d\n", i+1);
   // printf("name[1] %d\n", i+1);
    //printf("name[2] %d\n", i+1);
   // printf("name[3] %d\n", i+1);
    //printf("name[4] %d\n");
    // this format is wrong because that's not how loops work and we are repeating the same idea 5 times


// correct solution
printf("Enter name for student %d:", i + 1);



}




    return 0;
}

