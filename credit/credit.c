#include <stdio.h>
int main()
{   
    unsigned long long int number;
    int c = 0, visa;
    int numberArray[16], odd, sum = 0;
    do
    {
        printf("Number: ");
        if (scanf("%llu", &number) != 1)
        {
            while (getchar() != '\n')
                ;
        }
    }
    while (number < 100000000 || number > 9999999999999999);
    // printf("num = %llu \n", number);

    if (number > 100000000 && number < 9999999999999999)
    {
        while (number != 0)
        {

            numberArray[c] = number % 10;
            if (c % 2 == 0)
            {
                sum += numberArray[c];  
                // printf("Sum = %d ", sum);
            }
            else
            {   
                odd = 2 * numberArray[c];
                while (odd != 0)
                {   
                    sum += odd % 10;
                    odd /= 10;
                    // printf("Sum* = %d ", sum);
                }
            }
            number /= 10;
            // printf("Array = %d \n", numberArray[c]);
            c++;
        }
        if (sum % 10 == 0)
        {
            visa = (numberArray[c - 1] * 10) + numberArray[c - 2];
            if ((visa == 34 || visa == 37) && c == 15)
            {
                printf("AMEX\n");
            }
            else if (visa > 50 && visa < 56 && c == 16)
            {
                printf("MASTERCARD\n");
            }
            else if (numberArray[c - 1] == 4 && (c == 16 || c == 13))
            {
                printf("VISA\n");
            }
            else
            {
                printf("INVALID\n");
            }
            // printf("\nSum = %d\n", sum);
            // printf("valid %d\n",visa);
        }
        else
        {
            printf("INVALID\n");
        }
    }
    return 0;
}