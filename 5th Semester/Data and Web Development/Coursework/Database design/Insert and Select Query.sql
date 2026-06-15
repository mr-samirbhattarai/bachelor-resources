INSERT INTO customer (customername, address, email, phonenumber, createddate, gender, dob) VALUES
('Alice Johnson', '123 Maple St, NY', 'alice.johnson@email.com', '5551234567', SYSDATE, 'Female', DATE '1990-05-12'),
('Bob Smith', '456 Oak Ave, LA', 'bob.smith@email.com', '5559876543', SYSDATE, 'Male', DATE '1985-08-23'),
('Charlie Brown', '789 Pine Rd, TX', 'charlie.brown@email.com', '5551112222', SYSDATE, 'Male', DATE '1992-11-05'),
('Diana Prince', '321 Elm St, DC', 'diana.prince@email.com', '5553334444', SYSDATE, 'Female', DATE '1988-03-14'),
('Ethan Hunt', '654 Cedar Ave, NV', 'ethan.hunt@email.com', '5555556666', SYSDATE, 'Male', DATE '1978-07-13'),
('Fiona Gallagher', '987 Spruce Rd, IL', 'fiona.gallagher@email.com', '5557778888', SYSDATE, 'Female', DATE '1991-02-28'),
('George Martin', '159 Birch Blvd, FL', 'george.martin@email.com', '5559990000', SYSDATE, 'Male', DATE '1982-10-09'),
('Hannah Lee', '753 Willow Ln, WA', 'hannah.lee@email.com', '5552223333', SYSDATE, 'Female', DATE '1995-06-30'),
('Ian Somerhalder', '852 Aspen Ct, CO', 'ian.somerhalder@email.com', '5554445555', SYSDATE, 'Male', DATE '1979-12-08'),
('Julia Roberts', '951 Poplar St, GA', 'julia.roberts@email.com', '5556667777', SYSDATE, 'Female', DATE '1967-10-28');

SELECT * FROM customer;


INSERT INTO movie (title, duration, releasedate) VALUES
('Inception', 148, TO_DATE('2010-07-16', 'YYYY-MM-DD')),
('Avengers: Endgame', 181, TO_DATE('2019-04-26', 'YYYY-MM-DD')),
('The Dark Knight', 152, TO_DATE('2008-07-18', 'YYYY-MM-DD')),
('Interstellar', 169, TO_DATE('2014-11-07', 'YYYY-MM-DD')),
('Spider-Man: No Way Home', 148, TO_DATE('2021-12-17', 'YYYY-MM-DD')),
('Joker', 122, TO_DATE('2019-10-04', 'YYYY-MM-DD')),
('Titanic', 195, TO_DATE('1997-12-19', 'YYYY-MM-DD')),
('Black Panther', 134, TO_DATE('2018-02-16', 'YYYY-MM-DD')),
('Dune', 155, TO_DATE('2021-10-22', 'YYYY-MM-DD')),
('The Matrix', 136, TO_DATE('1999-03-31', 'YYYY-MM-DD'));

SELECT * FROM movie;


INSERT INTO genre (genrename) VALUES
('Action'),
('Adventure'),
('Drama'),
('Comedy'),
('Thriller'),
('Horror'),
('Sci-Fi'),
('Fantasy'),
('Romance'),
('Animation');

SELECT * FROM genre;


INSERT INTO language (languagename) VALUES
('English'),
('Nepali'),
('Hindi'),
('Telugu'),
('Tamil'),
('French'),
('German');

SELECT * FROM language;


INSERT INTO moviegenre (movieid, genreid) VALUES (1, 1);
INSERT INTO moviegenre (movieid, genreid) VALUES (1, 7);

INSERT INTO moviegenre (movieid, genreid) VALUES (2, 1);

INSERT INTO moviegenre (movieid, genreid) VALUES (3, 1);
INSERT INTO moviegenre (movieid, genreid) VALUES (3, 2);
INSERT INTO moviegenre (movieid, genreid) VALUES (3, 5);

INSERT INTO moviegenre (movieid, genreid) VALUES (4, 7);
INSERT INTO moviegenre (movieid, genreid) VALUES (4, 2);

INSERT INTO moviegenre (movieid, genreid) VALUES (5, 1);
INSERT INTO moviegenre (movieid, genreid) VALUES (5, 2);

INSERT INTO moviegenre (movieid, genreid) VALUES (6, 3);
INSERT INTO moviegenre (movieid, genreid) VALUES (6, 4);
INSERT INTO moviegenre (movieid, genreid) VALUES (6, 8);

INSERT INTO moviegenre (movieid, genreid) VALUES (7, 3);
INSERT INTO moviegenre (movieid, genreid) VALUES (7, 9);

INSERT INTO moviegenre (movieid, genreid) VALUES (8, 1);
INSERT INTO moviegenre (movieid, genreid) VALUES (8, 2);

INSERT INTO moviegenre (movieid, genreid) VALUES (9, 7);
INSERT INTO moviegenre (movieid, genreid) VALUES (9, 2);

SELECT * FROM moviegenre;


INSERT INTO movielanguage (movieid, languageid) VALUES (1, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (1, 6);

INSERT INTO movielanguage (movieid, languageid) VALUES (2, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (2, 4);

INSERT INTO movielanguage (movieid, languageid) VALUES (3, 1);

INSERT INTO movielanguage (movieid, languageid) VALUES (4, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (4, 6);

INSERT INTO movielanguage (movieid, languageid) VALUES (5, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (5, 3);

INSERT INTO movielanguage (movieid, languageid) VALUES (6, 1);

INSERT INTO movielanguage (movieid, languageid) VALUES (7, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (7, 6);
INSERT INTO movielanguage (movieid, languageid) VALUES (7, 2);

INSERT INTO movielanguage (movieid, languageid) VALUES (8, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (8, 3);


INSERT INTO movielanguage (movieid, languageid) VALUES (9, 1);
INSERT INTO movielanguage (movieid, languageid) VALUES (9, 4);

INSERT INTO movielanguage (movieid, languageid) VALUES (10, 5);

SELECT * FROM movielanguage;




INSERT INTO theater (theatername, theateraddress, totalhall) VALUES
('Kumari Cineplex', 'Putalisadak, Kathmandu', 2),
('Big Movies', 'Thamel, Kathmandu', 1),
('Sahara Cineplex', 'Pulchowk, Lalitpur', 3),
('Everest Cinema', 'Lakeside, Pokhara', 1),
('Himalayan Cinemas', 'Gograha, Biratnagar', 1),
('Mandala Theatre', 'Durbar Square, Bhaktapur', 1),
('Royal Cineplex', 'Rani Road, Birgunj', 1),
('Golden Screen', 'New Road, Hetauda', 1),
('Galaxy Cineplex', 'Narayangarh, Chitwan', 1),
('Sunrise Cinema', 'Bihar Chowk, Dharan', 2);

SELECT * FROM theater;



INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (1, 'Hall A', 150);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (1, 'Hall B', 120);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (2, 'Main Hall', 200);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (3, 'Hall 1', 130);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (3, 'Hall 2', 100);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (3, 'Hall 3', 120);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (4, 'Hall A', 180);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (5, 'Hall 1', 140);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (6, 'Grand Hall', 160);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (7, 'Hall A', 150);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (8, 'Hall 1', 120);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (9, 'Hall A', 180);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (10, 'Hall 1', 130);
INSERT INTO hall (theaterid, hallname, hallcapacity) VALUES (10, 'Hall 2', 130);
SELECT * FROM dual;

SELECT * FROM hall;



INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (1, 1, TO_DATE('2025-12-25', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-25 14:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (2, 2, TO_DATE('2025-12-25', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-25 18:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (3, 3, TO_DATE('2025-12-26', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-26 15:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (4, 4, TO_DATE('2025-12-27', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-27 16:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (5, 5, TO_DATE('2025-12-27', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-27 19:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (6, 6, TO_DATE('2025-12-28', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-28 14:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (7, 7, TO_DATE('2025-12-29', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-29 17:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (8, 8, TO_DATE('2025-12-30', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-30 16:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (9, 9, TO_DATE('2025-12-31', 'YYYY-MM-DD'), TO_TIMESTAMP('2025-12-31 15:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (9, 10, TO_DATE('2026-01-01', 'YYYY-MM-DD'), TO_TIMESTAMP('2026-01-01 14:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (10, 11, TO_DATE('2026-01-02', 'YYYY-MM-DD'), TO_TIMESTAMP('2026-01-02 18:00:00', 'YYYY-MM-DD HH24:MI:SS'));

INSERT INTO movieshow (movieid, hallid, showdate, showtime) 
VALUES (10, 12, TO_DATE('2026-01-03', 'YYYY-MM-DD'), TO_TIMESTAMP('2026-01-03 16:00:00', 'YYYY-MM-DD HH24:MI:SS'));


INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (1, 1, 250, 'paid');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (1, 2, 250, 'pending');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (2, 3, 200, 'unpaid');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (2, 4, 200, 'paid');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (3, 5, 300, 'pending');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (3, 6, 300, 'paid');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (4, 7, 280, 'cancelled');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (4, 8, 280, 'paid');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (5, 9, 200, 'pending');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (5, 10, 200, 'unpaid');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (6, 1, 250, 'paid');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (6, 2, 250, 'pending');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (7, 3, 280, 'paid');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (7, 4, 280, 'cancelled');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (8, 5, 300, 'pending');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (8, 6, 300, 'paid');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (9, 7, 200, 'unpaid');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (9, 8, 200, 'paid');

INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (10, 9, 250, 'pending');
INSERT INTO ticket (movieshowid, customerid, ticketprice, ticketstatus) VALUES (10, 10, 250, 'paid');

SELECT * FROM ticket;






