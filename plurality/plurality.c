#include <stdio.h>
#include <string.h>
#include <cs50.h>

typedef struct
{
    char name[100];
    int votes;
}candidate;

void vote(int num_p,candidate c[]);
void print_winner(int num_p,candidate c[]);

int main(int argc, char *argv[])
{
    if (argc < 2||argc > 10)
    {
        return 1;
    }
    int num_p = argc - 1;
    candidate c[9];

    for (int i = 0; i < num_p; i++){
        strcpy(c[i].name,argv[i+1]);
        c[i].votes=0;
    }
    
    vote(num_p,c);
    print_winner(num_p,c);
    return 0;
}

void vote(int num_p,candidate c[])
{
    int Num_vot=get_int("Number of votes: ");    

    
    for(int i = 0; i < Num_vot; i++){
        string voted=get_string("Vote: ");
        for(int j = 0; j < num_p; j++){
            if(!strcmp(c[j].name,voted)){
                c[j].votes++;
            }
        }
    }
}

void print_winner(int num_p,candidate c[])
{
    int a = 0;
    for (int i = 0; i < num_p; i++)
    {
        if(c[i].votes>a)
        {
            a=c[i].votes;
        }
    }
    for (int i = 0; i < num_p; i++){
        if(c[i].votes==a)
        {
            printf("%s\n",c[i].name);
        }
    }
    
}