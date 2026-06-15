CREATE TABLE customer (
    customerid   NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customername VARCHAR2(100) NOT NULL,
    email        VARCHAR2(100) NOT NULL UNIQUE,
    phonenumber  VARCHAR2(13) NOT NULL,
    gender VARCHAR2(10) NOT NULL,
    address      VARCHAR2(200),
    DOB          DATE NOT NULL,
    createddate  DATE DEFAULT SYSDATE NOT NULL
);

CREATE TABLE movie (
    movieid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR2(255) NOT NULL,
    duration NUMBER NOT NULL,
    releasedate DATE NOT NULL
);

CREATE TABLE genre (
    genreid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    genrename VARCHAR2(50) NOT NULL
);

CREATE TABLE moviegenre (
    movieid NUMBER NOT NULL,
    genreid NUMBER NOT NULL,
    CONSTRAINT pk_moviegenre PRIMARY KEY (movieid, genreid),
    CONSTRAINT fk_moviegenre_movie FOREIGN KEY (movieid) REFERENCES movie(movieid),
    CONSTRAINT fk_moviegenre_genre FOREIGN KEY (genreid) REFERENCES genre(genreid)
);

CREATE TABLE language(
    languageid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    languagename VARCHAR2(50) NOT NULL
);

CREATE TABLE movielanguage (
    movieid NUMBER NOT NULL,
    languageid NUMBER NOT NULL,
    CONSTRAINT pk_movielanguage PRIMARY KEY (movieid, languageid),
    CONSTRAINT fk_movielanguage_movie FOREIGN KEY (movieid) REFERENCES movie(movieid),
    CONSTRAINT fk_movielanguage_language FOREIGN KEY (languageid) REFERENCES language(languageid)
);

CREATE TABLE theater (
    theaterid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    theatername VARCHAR2(50) NOT NULL,
    theateraddress VARCHAR2(100) NOT NULL,
    totalhall NUMBER NOT NULL
);


CREATE TABLE hall (
    hallid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    theaterid NUMBER NOT NULL REFERENCES theater(theaterid),
    hallname VARCHAR2(50) NOT NULL,
    hallcapacity NUMBER NOT NULL
);

CREATE TABLE movieshow (
    movieshowid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    movieid NUMBER NOT NULL REFERENCES movie(movieid),
    hallid NUMBER NOT NULL REFERENCES hall(hallid),
    showdate DATE NOT NULL,
    showtime TIMESTAMP NOT NULL
);

CREATE TABLE ticket (
    ticketid NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    movieshowid NUMBER NOT NULL REFERENCES movieshow(movieshowid),
    customerid NUMBER NOT NULL REFERENCES customer(customerid),
    ticketprice NUMBER NOT NULL,
    ticketstatus VARCHAR2(10) NOT NULL 
        CHECK (ticketstatus IN ('paid', 'unpaid', 'pending', 'cancelled'))
);

COMMIT;