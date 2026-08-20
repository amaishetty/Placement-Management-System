CREATE DATABASE IF NOT EXISTS placement_db;
USE placement_db;

CREATE TABLE ADMIN (
    Admin_ID VARCHAR(10) PRIMARY KEY,
    Adm_Name VARCHAR(50),
    Adm_Email VARCHAR(100) UNIQUE,
    Admin_Password VARCHAR(50),
    Supper_Admin VARCHAR(10)
);
CREATE TABLE STUDENT(
    student_id VARCHAR(10) PRIMARY KEY,
    student_name VARCHAR(50),
    Department VARCHAR(50),
    Email VARCHAR(50) UNIQUE,
    Phone_no VARCHAR(15),
    CGPA DECIMAL(3,2),
    Passing_year YEAR,
    Resume_link VARCHAR(100),
    admin_id VARCHAR(10),
    FOREIGN KEY (admin_id) REFERENCES ADMIN(Admin_ID)
);
CREATE TABLE COMPANY(
    Company_id VARCHAR(10) PRIMARY KEY,
    Company_name VARCHAR(50),
    Location VARCHAR(100),
    Industry_Type VARCHAR(20),
    HR_Name VARCHAR(50),
    Contact_no VARCHAR(15),
    admin_id VARCHAR(10),
    FOREIGN KEY (admin_id) REFERENCES ADMIN(Admin_ID)
);
CREATE table JOB_ROLE(
    Job_id int PRIMARY KEY,
    Job_Title VARCHAR(50),
    Salary DECIMAL(10,2),
    Req_cgpa DECIMAL(3,2),
    Job_location VARCHAR(100),
    Job_Description VARCHAR(100),
    company_id VARCHAR(10),
    FOREIGN KEY (company_id) REFERENCES COMPANY(Company_id)
);
CREATE TABLE APPLICATION(
    Application_id  VARCHAR(10) PRIMARY KEY,
    Applicaion_date DATE,
    Status VARCHAR(15),
    student_id VARCHAR(10),
    job_id int,
    FOREIGN KEY (student_id) REFERENCES STUDENT(student_id),
    FOREIGN KEY (job_id) REFERENCES JOB_ROLE(Job_id)
);

CREATE TABLE STUDENT_LOGIN(
    student_Email VARCHAR(40),
    student_id VARCHAR(10)
);
INSERT INTO ADMIN VALUES
('AD01','Ramesh Shetty','ramesh1@outlook.com','ramesh@123',NULL),
('AD02','Suresh Kumar','suresh2@outlook.com','suresh@123',NULL),
('AD03','Anita Rao','anita3@outlook.com','anita@123','AD01'),
('AD04','Priya Nair','priya4@outlook.com','priya@123','AD01'),
('AD05','Rahul Sharma','rahul5@outlook.com','rahul@123','AD01'),
('AD06','Kiran Patel','kiran6@outlook.com','kiran@123','AD02'),
('AD07','Amit Verma','amit7@outlook.com','amit@123','AD02'),
('AD08','Neha Gupta','neha8@outlook.com','neha@123','AD02'),
('AD09','Vikram Reddy','vikram9@outlook.com','vikram@123','AD01'),
('AD10','Sneha Iyer','sneha10@outlook.com','sneha@123','AD02'),
('AD11','Arjun Menon','arjun11@outlook.com','arjun@123','AD02'),
('AD12','Pooja Singh','pooja12@outlook.com','pooja@123','AD01'),
('AD13','Nikhil Joshi','nikhil13@outlook.com','nikhil@123','AD02'),
('AD14','Divya Kulkarni','divya14@outlook.com','divya@123','AD02'),
('AD15','Rohit Das','rohit15@outlook.com','rohit@123','AD02'),
('AD16','Meera Pillai','meera16@outlook.com','meera@123','AD01'),
('AD17','Karthik Gowda','karthik17@outlook.com','karthik@123','AD02'),
('AD18','Asha Bhat','asha18@outlook.com','asha@123','AD01'),
('AD19','Varun Jain','varun19@outlook.com','varun@123','AD02'),
('AD20','Kavya Shetty','kavya20@outlook.com','kavya@123','AD01'),
('AD21','Deepak Naik','deepak21@outlook.com','deepak@123','AD01'),
('AD22','Lakshmi Nair','lakshmi22@outlook.com','lakshmi@123','AD01'),
('AD23','Manoj Shetty','manoj23@outlook.com','manoj@123','AD01'),
('AD24','Swathi Reddy','swathi24@outlook.com','swathi@123','AD02'),
('AD25','Aditya Rao','aditya25@outlook.com','aditya@123','AD02'),
('AD26','Isha Gupta','isha26@outlook.com','isha@123','AD02'),
('AD27','Gaurav Sharma','gaurav27@outlook.com','gaurav@123','AD02'),
('AD28','Nisha Patel','nisha28@outlook.com','nisha@123','AD02'),
('AD29','Harish Kumar','harish29@outlook.com','harish@123','AD01'),
('AD30','Shreya Iyer','shreya30@outlook.com','shreya@123','AD01');

INSERT INTO STUDENT VALUES
('S101','Priya Nair','AIML','priya1@outlook.com','9842295237',6.05,2026,'https://resume1.com','AD08'),
('S102','Anita Rao','AIML','anita2@outlook.com','9823829535',7.77,2023,'https://resume2.com','AD20'),
('S103','Neha Gupta','MECH','neha3@outlook.com','9859076642',6.80,2025,'https://resume3.com','AD17'),
('S104','Sneha Iyer','MECH','sneha4@outlook.com','9830824049',9.66,2022,'https://resume4.com','AD04'),
('S105','Pooja Singh','MECH','pooja5@outlook.com','9850399390',9.15,2026,'https://resume5.com','AD10'),
('S106','Divya Kulkarni','AIML','divya6@outlook.com','9835582995',7.98,2028,'https://resume6.com','AD17'),
('S107','Meera Pillai','MECH','meera7@outlook.com','9823345686',8.17,2024,'https://resume7.com','AD28'),
('S108','Asha Bhat','AIML','asha8@outlook.com','9826138194',6.48,2020,'https://resume8.com','AD07'),
('S109','Kavya Shetty','AIML','kavya9@outlook.com','9816714639',9.72,2023,'https://resume9.com','AD16'),
('S110','Lakshmi Nair','CSE','lakshmi10@outlook.com','9870699996',6.23,2026,'https://resume10.com','AD29'),
('S111','Swathi Reddy','MECH','swathi11@outlook.com','9811514801',6.97,2023,'https://resume11.com','AD17'),
('S112','Isha Gupta','ECE','isha12@outlook.com','9823564603',8.07,2025,'https://resume12.com','AD30'),
('S113','Nisha Patel','AIML','nisha13@outlook.com','9871754114',8.69,2028,'https://resume13.com','AD18'),
('S114','Shreya Iyer','ECE','shreya14@outlook.com','9878435420',6.46,2027,'https://resume14.com','AD26'),
('S115','Ananya Sharma','MECH','ananya15@outlook.com','9847585810',8.23,2027,'https://resume15.com','AD20'),
('S116','Ritika Das','CSE','ritika16@outlook.com','9847827190',6.49,2019,'https://resume16.com','AD28'),
('S117','Pallavi Rao','EEE','pallavi17@outlook.com','9838765765',9.04,2020,'https://resume17.com','AD02'),
('S118','Keerthi Gowda','EEE','keerthi18@outlook.com','9867822481',9.07,2027,'https://resume18.com','AD10'),
('S119','Bhavana Shetty','MECH','bhavana19@outlook.com','9861710477',6.48,2025,'https://resume19.com','AD07'),
('S120','Sanjana Nair','CSE','sanjana20@outlook.com','9846007035',7.40,2025,'https://resume20.com','AD30'),
('S121','Akshata Bhat','MECH','akshata21@outlook.com','9828936643',6.64,2026,'https://resume21.com','AD05'),
('S122','Tejaswini Rao','ECE','tejaswini22@outlook.com','9830766965',6.83,2026,'https://resume22.com','AD12'),
('S123','Chandana Shetty','EEE','chandana23@outlook.com','9847334184',9.58,2027,'https://resume23.com','AD11'),
('S124','Shruthi Iyer','CSE','shruthi24@outlook.com','9839787816',6.43,2027,'https://resume24.com','AD15'),
('S125','Nandini Rao','MECH','nandini25@outlook.com','9824108576',7.67,2024,'https://resume25.com','AD08'),
('S126','Harika Reddy','EEE','harika26@outlook.com','9845640656',8.39,2023,'https://resume26.com','AD03'),
('S127','Deepika Nair','MECH','deepika27@outlook.com','9831688217',8.18,2021,'https://resume27.com','AD13'),
('S128','Madhavi Bhat','CSE','madhavi28@outlook.com','9834252784',6.65,2024,'https://resume28.com','AD16'),
('S129','Vaishnavi Shetty','AIML','vaishnavi29@outlook.com','9822181677',7.10,2020,'https://resume29.com','AD05'),
('S130','Soumya Rao','AIML','soumya30@outlook.com','9857944433',9.31,2023,'https://resume30.com','AD20');
select * from student;

INSERT INTO COMPANY VALUES
('C01','TechNova Solutions','Hinjewadi Phase 1, Pune, Maharashtra','Manufacturing','Rohit Sharma','9710856341','AD28'),
('C02','NextGen Systems','T Nagar, Chennai, Tamil Nadu','IT','Priya Nair','9722196874','AD21'),
('C03','BlueWave Tech','T Nagar, Chennai, Tamil Nadu','Healthcare','Ankit Verma','9747663822','AD22'),
('C04','InnoSoft Pvt Ltd','OMR Road, Chennai, Tamil Nadu','Healthcare','Sneha Iyer','9780269871','AD22'),
('C05','SkyHigh Technologies','Electronic City, Bangalore, Karnataka','Healthcare','Karan Mehta','9721743196','AD17'),
('C06','AlphaByte Corp','T Nagar, Chennai, Tamil Nadu','Manufacturing','Divya Rao','9734746778','AD11'),
('C07','CodeSphere Ltd','Hitech City, Hyderabad, Telangana','IT','Rahul Shetty','9755778301','AD20'),
('C08','FutureEdge Solutions','Connaught Place, New Delhi, Delhi','Manufacturing','Neha Gupta','9713268088','AD28'),
('C09','PixelCraft Systems','MG Road, Bangalore, Karnataka','Healthcare','Arjun Reddy','9787849075','AD30'),
('C10','CyberNest Technologies','Electronic City, Bangalore, Karnataka','Education','Pooja Singh','9785456161','AD29'),
('C11','SoftLink Pvt Ltd','Hitech City, Hyderabad, Telangana','Finance','Vikas Jain','9746297332','AD21'),
('C12','DataBridge Corp','Hinjewadi Phase 1, Pune, Maharashtra','Manufacturing','Meera Pillai','9739207128','AD25'),
('C13','QuantumSoft Solutions','Andheri East, Mumbai, Maharashtra','Education','Nikhil Joshi','9778991414','AD09'),
('C14','BrightPath Tech','Hitech City, Hyderabad, Telangana','Manufacturing','Asha Bhat','9786916790','AD27'),
('C15','VisionWare Systems','Gachibowli, Hyderabad, Telangana','Manufacturing','Varun Patel','9722463161','AD17'),
('C16','LogicLoop Pvt Ltd','Andheri East, Mumbai, Maharashtra','Manufacturing','Kavya Shetty','9723782527','AD12'),
('C17','CloudCore Technologies','Andheri East, Mumbai, Maharashtra','Finance','Deepak Naik','9739083947','AD20'),
('C18','ByteFusion Corp','Electronic City, Bangalore, Karnataka','Education','Swathi Reddy','9766594373','AD15'),
('C19','NexOrbit Solutions','T Nagar, Chennai, Tamil Nadu','IT','Aditya Rao','9749409668','AD12'),
('C20','DigitalHive Tech','OMR Road, Chennai, Tamil Nadu','Healthcare','Isha Gupta','9772327864','AD20'),
('C21','CoreMatrix Systems','Baner Road, Pune, Maharashtra','Finance','Gaurav Sharma','9744072584','AD11'),
('C22','InfoPulse Pvt Ltd','Electronic City, Bangalore, Karnataka','IT','Nisha Patel','9792461074','AD14'),
('C23','SmartStack Technologies','Baner Road, Pune, Maharashtra','IT','Harish Kumar','9780321633','AD03'),
('C24','DevAxis Corp','Connaught Place, New Delhi, Delhi','Manufacturing','Shreya Iyer','9777286847','AD28'),
('C25','CodePeak Solutions','Andheri East, Mumbai, Maharashtra','Finance','Manoj Shetty','9734318658','AD03'),
('C26','TechVerse Systems','Baner Road, Pune, Maharashtra','IT','Lakshmi Nair','9760791408','AD06'),
('C27','NetGen Pvt Ltd','T Nagar, Chennai, Tamil Nadu','IT','Sanjay Bhat','9747174968','AD04'),
('C28','AlgoWorks Tech','Hitech City, Hyderabad, Telangana','Manufacturing','Tejaswini Rao','9782838060','AD30'),
('C29','DataNest Solutions','Baner Road, Pune, Maharashtra','Manufacturing','Kiran Kumar','9720849636','AD21'),
('C30','InfiTech Systems','Connaught Place, New Delhi, Delhi','Healthcare','Ananya Sharma','9743416975','AD24');


INSERT INTO JOB_ROLE VALUES
(1284,'Software Engineer',4.3,7.06,'OMR Road, Chennai, Tamil Nadu','Design and develop software applications and systems.','C17'),
(7395,'Data Analyst',10.9,8.94,'OMR Road, Chennai, Tamil Nadu','Analyze data to generate insights and support decision making.','C03'),
(4621,'ML Engineer',7.1,8.63,'Andheri East, Mumbai, Maharashtra','Build and deploy machine learning models.','C21'),
(9057,'Backend Developer',15.7,6.56,'Hinjewadi Phase 2, Pune, Maharashtra','Develop server-side logic and APIs.','C11'),
(3168,'Frontend Developer',17.6,6.29,'Hinjewadi Phase 2, Pune, Maharashtra','Create user interfaces and improve user experience.','C22'),
(8742,'Full Stack Developer',6.7,8.83,'Electronic City, Bangalore, Karnataka','Handle both frontend and backend development tasks.','C15'),
(5913,'DevOps Engineer',7.8,8.25,'Hitech City, Hyderabad, Telangana','Manage deployment pipelines and system infrastructure.','C08'),
(2407,'QA Tester',15.1,6.03,'Electronic City, Bangalore, Karnataka','Test software to ensure quality and reliability.','C25'),
(6839,'System Analyst',12.0,8.62,'Andheri East, Mumbai, Maharashtra','Evaluate system requirements and improve processes.','C16'),
(1576,'Cloud Engineer',14.6,6.48,'Electronic City, Bangalore, Karnataka','Manage cloud platforms and services.','C10'),
(9921,'AI Engineer',11.2,8.43,'Electronic City, Bangalore, Karnataka','Develop AI-based solutions and applications.','C04'),
(4085,'Database Administrator',5.2,6.98,'OMR Road, Chennai, Tamil Nadu','Maintain and manage database systems.','C27'),
(7316,'Cyber Security Analyst',10.6,6.74,'Hinjewadi Phase 2, Pune, Maharashtra','Protect systems from security threats.','C03'),
(2694,'Business Analyst',15.2,7.45,'Electronic City, Bangalore, Karnataka','Analyze business requirements and solutions.','C09'),
(8457,'Mobile App Developer',6.3,8.22,'OMR Road, Chennai, Tamil Nadu','Develop applications for mobile platforms.','C14'),
(6132,'Data Scientist',6.0,6.49,'Andheri East, Mumbai, Maharashtra','Extract insights using data and statistical models.','C20'),
(9784,'Network Engineer',5.9,6.93,'Hinjewadi Phase 2, Pune, Maharashtra','Design and maintain network systems.','C05'),
(3521,'IT Support Engineer',12.8,7.92,'Andheri East, Mumbai, Maharashtra','Provide technical support and troubleshooting.','C24'),
(7048,'Automation Engineer',14.0,8.56,'OMR Road, Chennai, Tamil Nadu','Develop automation scripts and tools.','C15'),
(1863,'Web Developer',11.0,8.03,'Electronic City, Bangalore, Karnataka','Build and maintain websites.','C17'),
(5297,'Research Engineer',13.2,6.46,'Andheri East, Mumbai, Maharashtra','Conduct technical research and innovation.','C21'),
(8640,'Product Engineer',10.8,8.01,'Hitech City, Hyderabad, Telangana','Develop and improve product features.','C15'),
(2375,'Technical Consultant',13.2,6.99,'Hitech City, Hyderabad, Telangana','Provide technical guidance and solutions.','C26'),
(6901,'Big Data Engineer',17.3,7.60,'Electronic City, Bangalore, Karnataka','Handle large-scale data processing systems.','C11'),
(4138,'Software Tester',5.1,8.55,'Andheri East, Mumbai, Maharashtra','Perform testing and bug identification.','C23'),
(7529,'UI/UX Designer',4.4,7.21,'Electronic City, Bangalore, Karnataka','Design user interfaces and improve usability.','C23'),
(9816,'Embedded Systems Engineer',17.9,6.42,'Electronic City, Bangalore, Karnataka','Develop software for embedded systems.','C14'),
(3054,'Game Developer',8.8,8.49,'Electronic City, Bangalore, Karnataka','Design and develop games.','C17'),
(6672,'Python Developer',14.1,6.91,'Electronic City, Bangalore, Karnataka','Develop applications using Python.','C26'),
(1498,'Java Developer',7.6,7.04,'Hinjewadi Phase 2, Pune, Maharashtra','Develop applications using Java.','C09');

INSERT INTO APPLICATION
(Application_id, Applicaion_date, Status, student_id, job_id)
VALUES
('A001','2025-03-10','Rejected','S129',1284),
('A002','2025-02-12','Applied','S105',7395),
('A003','2025-05-16','Applied','S122',4621),
('A004','2024-07-22','Selected','S112',9057),
('A005','2024-07-22','Shortlisted','S123',3168),
('A006','2025-07-27','Applied','S106',8742),
('A007','2025-01-05','Rejected','S130',5913),
('A008','2025-01-19','Rejected','S116',2407),
('A009','2024-08-25','Rejected','S124',6839),
('A010','2024-12-20','Shortlisted','S124',1576),
('A011','2025-07-21','Applied','S101',9921),
('A012','2025-05-01','Applied','S121',4085),
('A013','2024-08-12','Shortlisted','S125',7316),
('A014','2025-03-07','Selected','S123',2694),
('A015','2024-10-07','Rejected','S127',8457),
('A016','2024-11-24','Selected','S107',6132),
('A017','2025-03-19','Selected','S127',9784),
('A018','2025-06-07','Applied','S130',3521),
('A019','2025-07-19','Applied','S128',7048),
('A020','2024-07-13','Applied','S110',1863),
('A021','2024-08-20','Selected','S127',5297),
('A022','2024-09-08','Shortlisted','S114',8640),
('A023','2025-05-03','Shortlisted','S118',2375),
('A024','2025-04-23','Shortlisted','S125',6901),
('A025','2025-08-17','Selected','S104',4138),
('A026','2025-03-09','Rejected','S123',7529),
('A027','2024-08-29','Selected','S112',9816),
('A028','2024-11-03','Selected','S123',3054),
('A029','2024-12-12','Applied','S110',6672),
('A030','2024-09-27','Rejected','S105',1498);

INSERT INTO STUDENT_LOGIN (student_Email, student_id)
VALUES
('priya1@outlook.com','S101'),
('anita2@outlook.com','S102'),
('neha3@outlook.com','S103'),
('sneha4@outlook.com','S104'),
('pooja5@outlook.com','S105'),
('divya6@outlook.com','S106'),
('meera7@outlook.com','S107'),
('asha8@outlook.com','S108'),
('kavya9@outlook.com','S109'),
('lakshmi10@outlook.com','S110'),
('swathi11@outlook.com','S111'),
('isha12@outlook.com','S112'),
('nisha13@outlook.com','S113'),
('shreya14@outlook.com','S114'),
('ananya15@outlook.com','S115'),
('ritika16@outlook.com','S116'),
('pallavi17@outlook.com','S117'),
('keerthi18@outlook.com','S118'),
('bhavana19@outlook.com','S119'),
('sanjana20@outlook.com','S120'),
('akshata21@outlook.com','S121'),
('tejaswini22@outlook.com','S122'),
('chandana23@outlook.com','S123'),
('shruthi24@outlook.com','S124'),
('nandini25@outlook.com','S125'),
('harika26@outlook.com','S126'),
('deepika27@outlook.com','S127'),
('madhavi28@outlook.com','S128'),
('vaishnavi29@outlook.com','S129'),
('soumya30@outlook.com','S130');


select * from admin;
select * from student;
select * from company;
select * from job_role;
select * from application;