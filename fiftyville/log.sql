-- Keep a log of any SQL queries you execute as you solve the mystery.

--interviews report
select description from crime_scene_reports where year = 2025 and month = 7 and day = 28 and street = "Humphrey Street";
-- Theft of the CS50 duck took place at 10:15am at the Humphrey Street bakery. Interviews were conducted today with three witnesses who were present at the time – each of their interview transcripts mentions the bakery.

--individual testimonies
select * from interviews where year = 2025 and month = 7 and day = 28;
--Sometime within ten minutes of the theft, I saw the thief get into a car in the bakery parking lot and drive away. If you have security footage from the bakery parking lot, you might want to look for cars that left the parking lot in that time frame.
--I don't know the thief's name, but it was someone I recognized. Earlier this morning, before I arrived at Emma's bakery, I was walking by the ATM on Leggett Street and saw the thief there withdrawing some money.
--As the thief was leaving the bakery, they called someone who talked to them for less than a minute. In the call, I heard the thief say that they were planning to take the earliest flight out of Fiftyville tomorrow. The thief then asked the person on the other end of the phone to purchase the flight ticket.

--The suspects, according to the first testimony 
select * from people where license_plate in (
    select license_plate from bakery_security_logs where year = 2025 and month = 7 and day = 28 and hour = 10 and minute > 15 and minute < 25 and activity = "exit");
/*
221103|Vanessa|(725) 555-4692|2963008352|5P2BI95
243696|Barry|(301) 555-4174|7526138472|6P58WS2
396669|Iman|(829) 555-5269|7049073643|L93JTIZ
398010|Sofia|(130) 555-0289|1695452385|G412CB7
467400|Luca|(389) 555-5198|8496433585|4328GD8
514354|Diana|(770) 555-1861|3592750733|322W7JE
560886|Kelsey|(499) 555-9472|8294398571|0NTHK55
686048|Bruce|(367) 555-5533|5773159633|94KL13X
*/

--The suspects, according to the second testimony 
select * from people where id in (
    select person_id from bank_accounts where account_number in (
        select account_number from atm_transactions where year = 2025 and month = 7 and day = 28 and atm_location = "Leggett Street" and transaction_type = "withdraw"));
/*
395717|Kenny|(826) 555-1652|9878712108|30G67EN
396669|Iman|(829) 555-5269|7049073643|L93JTIZ
438727|Benista|(338) 555-6650|9586786673|8X428L0
449774|Taylor|(286) 555-6063|1988161715|1106N58
458378|Brooke|(122) 555-4581|4408372428|QX4YZN3
467400|Luca|(389) 555-5198|8496433585|4328GD8
514354|Diana|(770) 555-1861|3592750733|322W7JE
686048|Bruce|(367) 555-5533|5773159633|94KL13X
*/

--The suspects, according to the third testimony 
select * from people where passport_number in (
    select passport_number from passengers where flight_id in (
        select id from flights where year = 2025 and month = 7 and day = 29 and origin_airport_id = (
            select id from airports where city = "Fiftyville")order by hour asc limit 1))
and phone_number in (
    select caller from phone_calls where year = 2025 and month = 7 and day = 28 and duration < 60);
/*
395717|Kenny|(826) 555-1652|9878712108|30G67EN
398010|Sofia|(130) 555-0289|1695452385|G412CB7
449774|Taylor|(286) 555-6063|1988161715|1106N58
560886|Kelsey|(499) 555-9472|8294398571|0NTHK55
686048|Bruce|(367) 555-5533|5773159633|94KL13X
*/

--Git the common suspects according to all testimonies
select * from people where license_plate in (
    select license_plate from bakery_security_logs where year = 2025 and month = 7 and day = 28 and hour = 10 and minute > 15 and minute < 25 and activity = "exit")
and id in (
    select person_id from bank_accounts where account_number in (
        select account_number from atm_transactions where year = 2025 and month = 7 and day = 28 and atm_location = "Leggett Street" and transaction_type = "withdraw"))
and passport_number in (
    select passport_number from passengers where flight_id in (
        select id from flights where year = 2025 and month = 7 and day = 29 and origin_airport_id = (
            select id from airports where city = "Fiftyville")order by hour asc limit 1))
and phone_number in (
    select caller from phone_calls where year = 2025 and month = 7 and day = 28 and duration < 60);
--686048|Bruce|(367) 555-5533|5773159633|94KL13X


--finding where did he escape
select city from airports where id in (
    select destination_airport_id from flights where id = (
        select flight_id from passengers where passport_number = 5773159633));
--New York City

select name from people where phone_number in (
    select receiver from phone_calls where caller = "(367) 555-5533" and year = 2025 and month = 7 and day = 28 and duration < 60);
--Robin