CREATE DATABASE aptitude_system;
USE aptitude_system;
CREATE TABLE valid_students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(50) UNIQUE,
    name VARCHAR(100),
    class VARCHAR(50)
);
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(50) UNIQUE,
    name VARCHAR(100),
    password VARCHAR(100),
    FOREIGN KEY (roll_no) REFERENCES valid_students(roll_no)
);
CREATE TABLE sections (
    id INT AUTO_INCREMENT PRIMARY KEY,
    section_name VARCHAR(100) UNIQUE
);
INSERT INTO sections (section_name) VALUES
('Quant_Work_Time'),
('Quant_Time_Distance'),
('Quant_Number_System'),
('Reasoning_Logic'),
('Verbal_English');
CREATE TABLE questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    section_id INT,
    question TEXT,
    optionA TEXT,
    optionB TEXT,
    optionC TEXT,
    optionD TEXT,
    correct_option CHAR(1),
    difficulty VARCHAR(20),
    FOREIGN KEY (section_id) REFERENCES sections(id)
);
CREATE TABLE tests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    test_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id)
);
CREATE TABLE test_answers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    test_id INT,
    question_id INT,
    selected_option CHAR(1),
    is_correct BOOLEAN,
    time_taken FLOAT,
    FOREIGN KEY (test_id) REFERENCES tests(id),
    FOREIGN KEY (question_id) REFERENCES questions(id)
);
CREATE TABLE section_status (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    section_id INT,
    status ENUM('not_started','completed') DEFAULT 'not_started',
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (section_id) REFERENCES sections(id)
);
INSERT INTO questions 
(section_id, question, optionA, optionB, optionC, optionD, correct_option, difficulty)
VALUES
(1,'A can do a work in 12 days, B in 18 days. They work alternately starting with A. In how many days work finishes?','14','13','15','16','B','Hard'),
(1,'A does 1/3 work in 5 days. Total time?','10','12','15','20','C','Medium'),
(1,'A is twice efficient as B. Together they finish in 12 days. A alone?','16','18','20','24','B','Hard'),
(1,'A+B=10 days, B+C=12 days, A+C=15 days. A alone?','20','24','30','18','A','Hard'),
(1,'Pipe A fills tank in 10 hrs, B empties in 15 hrs. Time to fill?','30','25','20','18','A','Hard'),
(1,'If 6 men complete work in 12 days, 8 men will?','9','8','10','12','A','Medium'),
(1,'Efficiency ratio A:B=2:3, B:C=4:5 → A:C=?','8:15','6:10','2:5','3:5','A','Hard'),
(1,'A can do work in 20 days, B in 30 days. Work done in 5 days together?','1/4','1/5','1/3','1/6','A','Medium'),
(1,'A completes half work in 4 days. Remaining time?','4','6','8','10','C','Hard'),
(1,'3 men or 4 women do work in 10 days. 6 men + 8 women?','5','6','4','8','A','Hard');
INSERT INTO questions VALUES
(NULL,2,'Train 150m crosses pole in 10 sec. Speed?','54 km/h','36 km/h','72 km/h','60 km/h','A','Medium'),
(NULL,2,'Two trains opposite: 40 & 60 km/h. Distance in 3 hrs?','300','250','200','280','A','Medium'),
(NULL,2,'Man walks 4 km/h, returns 6 km/h. Avg speed?','4.8','5','5.5','4.5','A','Hard'),
(NULL,2,'Boat speed 10 km/h, stream 2 km/h. Downstream?','12','8','10','14','A','Easy'),
(NULL,2,'Train crosses platform twice length. Ratio time?','1:2','2:1','3:2','1:3','A','Hard'),
(NULL,2,'Car covers 180 km at 60 km/h. Time?','3','2','4','5','A','Easy'),
(NULL,2,'Speed ratio 2:3, time ratio?','3:2','2:3','1:2','2:1','A','Medium'),
(NULL,2,'Cyclist 20 km/h for 2 hr, 10 km/h for 1 hr. Avg?','16.67','15','18','14','A','Hard'),
(NULL,2,'Train 200m passes pole in 20 sec. Speed?','36','30','40','50','A','Medium'),
(NULL,2,'A→B 60 km, speed 30 km/h. Return 20 km/h avg?','24','25','26','23','A','Hard');
INSERT INTO questions VALUES
(NULL,3,'Find remainder of 7^100 ÷ 6','1','0','2','3','A','Hard'),
(NULL,3,'LCM of 24, 36, 48','144','72','96','120','A','Medium'),
(NULL,3,'HCF of 252, 198','18','36','9','12','A','Medium'),
(NULL,3,'Smallest number divisible by 3,4,5?','60','30','120','90','A','Easy'),
(NULL,3,'Digits in 2^100?','31','30','29','32','A','Hard'),
(NULL,3,'Unit digit of 3^57','7','9','3','1','A','Medium'),
(NULL,3,'Sum of first 50 natural numbers','1275','1250','1300','1200','A','Medium'),
(NULL,3,'Prime numbers between 10–20?','4','5','6','3','A','Easy'),
(NULL,3,'Next: 2,6,7,21,22,66,?','67','68','69','70','A','Hard'),
(NULL,3,'If a/b=2/3, b/c=4/5 → a/c?','8/15','2/5','3/10','4/15','A','Hard');
INSERT INTO questions VALUES
(NULL,4,'Find next: 3,9,27,81,?','243','200','220','250','A','Easy'),
(NULL,4,'Odd: Cow, Dog, Tiger, Car','Car','Dog','Cow','Tiger','A','Easy'),
(NULL,4,'Coding: CAT=24, DOG=?','26','28','30','32','A','Medium'),
(NULL,4,'Mirror: 123 → ?','321','213','132','231','A','Easy'),
(NULL,4,'Series: 2,4,12,48,?','240','200','180','300','A','Hard'),
(NULL,4,'A>B, B>C → A?C','>','<','=','None','A','Easy'),
(NULL,4,'Direction: N→E→S→W final?','West','North','East','South','A','Medium'),
(NULL,4,'Find odd: 16,25,36,49,60','60','25','36','49','A','Easy'),
(NULL,4,'Series: 5,10,20,40,?','80','60','100','120','A','Easy'),
(NULL,4,'Coding: PEN→QFO, BOOK→?','CPPL','DPPL','CPQM','DQQM','A','Hard');
INSERT INTO questions VALUES
(NULL,5,'Synonym of "Abundant"','Plenty','Scarce','Little','Few','A','Medium'),
(NULL,5,'Antonym of "Candid"','Honest','Frank','Secretive','Open','C','Medium'),
(NULL,5,'Correct sentence','She has done it','She have done it','She do it','She did done','A','Easy'),
(NULL,5,'Fill: He ___ going','is','are','am','be','A','Easy'),
(NULL,5,'Synonym of "Brief"','Short','Long','Big','Wide','A','Easy'),
(NULL,5,'Antonym of "Expand"','Contract','Grow','Increase','Extend','A','Medium'),
(NULL,5,'Correct spelling','Environment','Enviroment','Environmant','Enviornment','A','Easy'),
(NULL,5,'Idiom: Break the ice','Start conversation','Stop','Break glass','Freeze','A','Medium'),
(NULL,5,'Fill: They ___ completed work','have','has','had','having','A','Easy'),
(NULL,5,'Synonym of "Rapid"','Fast','Slow','Late','Delay','A','Easy');
INSERT INTO students (name,email,is_allowed) VALUES
('Aarav Sharma','aarav.sharma1@gmail.com',1),
('Vivaan Patil','vivaan.patil2@gmail.com',1),
('Aditya Singh','aditya.singh3@gmail.com',1),
('Arjun Verma','arjun.verma4@gmail.com',1),
('Sai Kumar','sai.kumar5@gmail.com',1),
('Krishna Iyer','krishna.iyer6@gmail.com',1),
('Rohan Mehta','rohan.mehta7@gmail.com',1),
('Rahul Deshmukh','rahul.deshmukh8@gmail.com',1),
('Karan Shah','karan.shah9@gmail.com',1),
('Yash Joshi','yash.joshi10@gmail.com',1),

('Ananya Gupta','ananya.gupta11@gmail.com',1),
('Diya Nair','diya.nair12@gmail.com',1),
('Ishita Kulkarni','ishita.kulkarni13@gmail.com',1),
('Sneha Reddy','sneha.reddy14@gmail.com',1),
('Pooja Sharma','pooja.sharma15@gmail.com',1),
('Neha Patil','neha.patil16@gmail.com',1),
('Riya Singh','riya.singh17@gmail.com',1),
('Kavya Iyer','kavya.iyer18@gmail.com',1),
('Meera Joshi','meera.joshi19@gmail.com',1),
('Aditi Verma','aditi.verma20@gmail.com',1),

('Siddharth Jain','siddharth.jain21@gmail.com',1),
('Manish Yadav','manish.yadav22@gmail.com',1),
('Nikhil Gupta','nikhil.gupta23@gmail.com',1),
('Abhishek Mishra','abhishek.mishra24@gmail.com',1),
('Vikas Tiwari','vikas.tiwari25@gmail.com',1),
('Harsh Agarwal','harsh.agarwal26@gmail.com',1),
('Aman Saxena','aman.saxena27@gmail.com',1),
('Deepak Chauhan','deepak.chauhan28@gmail.com',1),
('Ritesh Pandey','ritesh.pandey29@gmail.com',1),
('Sumit Arora','sumit.arora30@gmail.com',1),

('Tanvi Desai','tanvi.desai31@gmail.com',1),
('Rutuja Patil','rutuja.patil32@gmail.com',1),
('Shruti Kulkarni','shruti.kulkarni33@gmail.com',1),
('Prachi Joshi','prachi.joshi34@gmail.com',1),
('Komal Shah','komal.shah35@gmail.com',1),
('Nisha Mehta','nisha.mehta36@gmail.com',1),
('Swati Gupta','swati.gupta37@gmail.com',1),
('Payal Jain','payal.jain38@gmail.com',1),
('Simran Kaur','simran.kaur39@gmail.com',1),
('Jaspreet Singh','jaspreet.singh40@gmail.com',1),

('Omkar Sawant','omkar.sawant41@gmail.com',1),
('Tejas Jadhav','tejas.jadhav42@gmail.com',1),
('Akash More','akash.more43@gmail.com',1),
('Saurabh Shinde','saurabh.shinde44@gmail.com',1),
('Pratik Salunkhe','pratik.salunkhe45@gmail.com',1),
('Nilesh Pawar','nilesh.pawar46@gmail.com',1),
('Ganesh Kadam','ganesh.kadam47@gmail.com',1),
('Mahesh Bhosale','mahesh.bhosale48@gmail.com',1),
('Santosh Gaikwad','santosh.gaikwad49@gmail.com',1),
('Vishal Chavan','vishal.chavan50@gmail.com',1);

INSERT INTO valid_students (roll_no, name) VALUES
('RS001','Aarav Sharma'),
('RS002','Vivaan Patil'),
('RS003','Aditya Singh'),
('RS004','Arjun Verma'),
('RS005','Sai Kumar'),
('RS006','Krishna Iyer'),
('RS007','Rohan Mehta'),
('RS008','Rahul Deshmukh'),
('RS009','Karan Shah'),
('RS010','Yash Joshi'),

('RS011','Ananya Gupta'),
('RS012','Diya Nair'),
('RS013','Ishita Kulkarni'),
('RS014','Sneha Reddy'),
('RS015','Pooja Sharma'),
('RS016','Neha Patil'),
('RS017','Riya Singh'),
('RS018','Kavya Iyer'),
('RS019','Meera Joshi'),
('RS020','Aditi Verma'),

('RS021','Siddharth Jain'),
('RS022','Manish Yadav'),
('RS023','Nikhil Gupta'),
('RS024','Abhishek Mishra'),
('RS025','Vikas Tiwari'),
('RS026','Harsh Agarwal'),
('RS027','Aman Saxena'),
('RS028','Deepak Chauhan'),
('RS029','Ritesh Pandey'),
('RS030','Sumit Arora'),

('RS031','Tanvi Desai'),
('RS032','Rutuja Patil'),
('RS033','Shruti Kulkarni'),
('RS034','Prachi Joshi'),
('RS035','Komal Shah'),
('RS036','Nisha Mehta'),
('RS037','Swati Gupta'),
('RS038','Payal Jain'),
('RS039','Simran Kaur'),
('RS040','Jaspreet Singh'),

('RS041','Omkar Sawant'),
('RS042','Tejas Jadhav'),
('RS043','Akash More'),
('RS044','Saurabh Shinde'),
('RS045','Pratik Salunkhe'),
('RS046','Nilesh Pawar'),
('RS047','Ganesh Kadam'),
('RS048','Mahesh Bhosale'),
('RS049','Santosh Gaikwad'),
('RS050','Vishal Chavan');
select* from valid_students;
USE aptitude_system;
select* from valid_students;
select* from students;
SELECT * FROM test_answers;
USE aptitude_system;
SELECT * FROM test_answers;
SELECT * from STUDENTS;
select* from valid_students;
INSERT INTO students (roll_no, name, password) VALUES
('RS033','Shruti Kulkarni', 'shruti@33'),
('RS041','Omkar Sawant', 'omkar@41');
DROP DATABASE aptitude_system;
CREATE DATABASE aptitude_system;
USE aptitude_system;



