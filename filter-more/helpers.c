#include "helpers.h"
#include <math.h>
#include <stdio.h>

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int avr = 
                round((image[i][j].rgbtRed + image[i][j].rgbtBlue + image[i][j].rgbtGreen) / 3.0);
            image[i][j].rgbtRed = avr;
            image[i][j].rgbtBlue = avr;
            image[i][j].rgbtGreen = avr;
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE copy[1][width];
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            copy[0][width - j - 1] = image[i][j];
        }
        for (int j = 0; j < width; j++)
        {
            image[i][j] = copy[0][j];
        }
    }
    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE copy[height][width];
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            copy[i][j] = image[i][j];
        }
    }
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int dev = 0;
            int sumR = 0;
            int sumG = 0;
            int sumB = 0;
            for (int k = 0; k < 3; k++)
            {
                for (int l = 0; l < 3; l++)
                {
                    int a = i + k - 1;
                    int b = j + l - 1;
                    if (a >= 0 && a < height && b >= 0 && b < width)
                    {
                        sumR += copy[a][b].rgbtRed;
                        sumG += copy[a][b].rgbtGreen;
                        sumB += copy[a][b].rgbtBlue;
                        dev++;
                    }
                }
            }
            image[i][j].rgbtRed = round((float) sumR / dev);
            image[i][j].rgbtGreen = round((float) sumG / dev);
            image[i][j].rgbtBlue = round((float) sumB / dev);
        }
    }
    return;
}

// Detect edges
void edges(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE copy[height][width];
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            copy[i][j] = image[i][j];
        }
    }
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int Rx = 0;
            int Ry = 0;
            int Gx = 0;
            int Gy = 0;
            int By = 0;
            int Bx = 0;
            for (int k = 0; k < 3; k++)
            {
                for (int l = 0; l < 3; l++)
                {
                    int a = i + k - 1;
                    int b = j + l - 1;
                    int c = l - 1;
                    int d = k - 1;
                    if (k == 1)
                    {
                        c *= 2;
                    }
                    if (l == 1)
                    {
                        d *= 2;
                    }

                    if (a >= 0 && a < height && b >= 0 && b < width)
                    {
                        Rx += copy[a][b].rgbtRed * c;
                        Ry += copy[a][b].rgbtRed * d;
                        Gx += copy[a][b].rgbtGreen * c;
                        Gy += copy[a][b].rgbtGreen * d;
                        Bx += copy[a][b].rgbtBlue * c;
                        By += copy[a][b].rgbtBlue * d;
                    }
                }
            }

            int R = round((float) sqrt(pow(Rx, 2) + pow(Ry, 2)));
            int G = round((float) sqrt(pow(Gx, 2) + pow(Gy, 2)));
            int B = round((float) sqrt(pow(Bx, 2) + pow(By, 2)));
            
            if (R > 255)
            {
                image[i][j].rgbtRed = 255;
            }
            else
            {
                image[i][j].rgbtRed = R;
            }
            if (G > 255)
            {
                image[i][j].rgbtGreen = 255;
            }
            else
            {
                image[i][j].rgbtGreen = G;
            }
            if (B > 255)
            {
                image[i][j].rgbtBlue = 255;
            }
            else
            {
                image[i][j].rgbtBlue = B;
            }
        }
    }
    return;
}
